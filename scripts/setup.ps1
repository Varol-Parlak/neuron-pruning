$ErrorActionPreference = "Stop"
Set-Location "$PSScriptRoot\.."
if (!(Test-Path .venv\Scripts\python.exe)) {
    uv venv --python 3.12 .venv
    if ($LASTEXITCODE) { exit $LASTEXITCODE }
}
uv pip install --python .venv\Scripts\python.exe --no-cache --index https://download.pytorch.org/whl/cu128 --index-strategy first-index -r requirements.txt
if ($LASTEXITCODE) { exit $LASTEXITCODE }
& .venv\Scripts\python.exe -c "import torch; assert torch.cuda.is_available() and torch.cuda.is_bf16_supported(); print(torch.cuda.get_device_name())"
exit $LASTEXITCODE
