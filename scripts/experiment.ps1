# Resume the entire experiment from the last complete question in each mode.
param(
    [ValidateSet("pilot", "sampled", "full")]
    [string]$Through = "full"
)
$ErrorActionPreference = "Stop"
Set-Location "$PSScriptRoot\.."
$python = ".\.venv\Scripts\python.exe"
if (!(Test-Path -LiteralPath $python)) {
    throw "Run scripts/setup.ps1 first."
}

function Invoke-StudyScript([string]$Name, [string]$Mode) {
    $arguments = @("-u", "scripts/$Name.py")
    if ($Mode) { $arguments += $Mode }
    & $python @arguments
    if ($LASTEXITCODE) { throw "$Name $Mode failed with code $LASTEXITCODE." }
}

Invoke-StudyScript "prepare"
foreach ($mode in "pilot", "sampled", "full") {
    if ($mode -eq "pilot") {
        Invoke-StudyScript "run" $mode
    } else {
        Invoke-StudyScript "study" $mode
    }
    Invoke-StudyScript "review" $mode
    Invoke-StudyScript "analysis" $mode
    Invoke-StudyScript "report" $mode
    Invoke-StudyScript "check_results" $mode
    if ($mode -eq "full") {
        Invoke-StudyScript "efficiency" "--diagnostic"
        Invoke-StudyScript "report" "full"
        Invoke-StudyScript "animate" "all"
    }
    if ($mode -eq $Through) { break }
}
