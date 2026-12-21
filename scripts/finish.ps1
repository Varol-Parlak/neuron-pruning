# Complete reporting after an existing full study process exits.
param([int]$WaitFor, [switch]$CommitResults, [switch]$Accelerate, [switch]$CacheBlocks, [switch]$Priority)
$ErrorActionPreference = "Stop"
Set-Location "$PSScriptRoot\.."
$python = ".\.venv\Scripts\python.exe"
if ($WaitFor) { Wait-Process -Id $WaitFor -ErrorAction SilentlyContinue }

function Invoke-FullStep([string]$Script, [string]$Argument) {
    & $python -u "scripts/$Script.py" $Argument
    if ($LASTEXITCODE) { throw "Study step failed: $Script $Argument" }
}

$expected = 34 * 805
$observed = (Get-Content -LiteralPath .work/full/answers.jsonl | Measure-Object -Line).Lines
if ($observed -lt $expected) {
    if ($Priority) {
        & $python -u scripts/priority.py
        if ($LASTEXITCODE) { Write-Warning "Preview interrupted. Resuming all unfinished batches." }
    }
    if ($CacheBlocks) {
        & $python -u scripts/cache_blocks.py
        if ($LASTEXITCODE) {
            Write-Warning "Block decoding interrupted. Resuming with grouped SDPA."
            & $python -u scripts/accelerate.py
            if ($LASTEXITCODE) { Invoke-FullStep "study" "full" }
        }
    } elseif ($Accelerate) {
        & $python -u "scripts/accelerate.py"
        if ($LASTEXITCODE) {
            Write-Warning "Accelerated process failed. Resuming the original engine at the latest checkpoint."
            Invoke-FullStep "study" "full"
        }
    } else {
        Invoke-FullStep "study" "full"
    }
}
Invoke-FullStep "review" "full"
Invoke-FullStep "analysis" "full"
Invoke-FullStep "check_results" "full"
Invoke-FullStep "report" "full"
if (!(Test-Path -LiteralPath results/full/efficiency.json)) {
    Invoke-FullStep "efficiency" "--diagnostic"
}
Invoke-FullStep "report" "full"
Invoke-FullStep "animate" "masks"
if ($CommitResults) {
    $paths = @("results/full", "results/layer_analysis", "figures/full")
    git add -- $paths
    if ($LASTEXITCODE) { throw "Could not stage full results." }
    git commit --only -m "Record audited full grid, layer contrasts and physical diagnostics" -- $paths
    if ($LASTEXITCODE) { throw "Could not commit full results." }
}
