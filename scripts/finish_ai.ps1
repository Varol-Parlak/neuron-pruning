# Publish the blinded AI review separately from the frozen evaluations.
param([switch]$WaitForReview)
$ErrorActionPreference = "Stop"
Set-Location "$PSScriptRoot\.."
$python = ".\.venv\Scripts\python.exe"
function Invoke-ReviewStep([string]$ScriptName, [string]$Mode) {
    $arguments = @("-u", "scripts/$ScriptName.py")
    if ($Mode) { $arguments += $Mode }
    & $python @arguments
    if ($LASTEXITCODE) { throw "Failed to run $ScriptName $Mode" }
}
if ($WaitForReview) {
    $deadline = (Get-Date).AddHours(2)
    while (!(Test-Path -LiteralPath ".work\ai-review-2560\pilot\labels.json") -or
           !(Test-Path -LiteralPath ".work\ai-review-2560\full\labels.json")) {
        if ((Get-Date) -gt $deadline) { throw "Waiting for review timed out." }
        Start-Sleep -Seconds 3
    }
} else {
    Invoke-ReviewStep "ai_review"
}
Invoke-ReviewStep "ai_results"
Invoke-ReviewStep "check_ai"
Invoke-ReviewStep "judge_checks"
Invoke-ReviewStep "ai_report"
foreach ($mode in "full", "sampled", "pilot") {
    Invoke-ReviewStep "report" $mode
    Invoke-ReviewStep "check_results" $mode
}
Invoke-ReviewStep "progress"
