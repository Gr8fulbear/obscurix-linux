# Run from the repository root; no downloads, installation or persistent settings.
$ErrorActionPreference = 'Stop'
$locationBefore = (Get-Location).Path
$lsBefore = (Get-Command ls).Definition
$pythonBefore = (Get-Command python).Source
$encodingBefore = $env:PYTHONIOENCODING
$env:PYTHONIOENCODING = 'utf-8'
try {
    python scripts/validate.py | Tee-Object -FilePath docs/validation/portable-results.txt
    if ($LASTEXITCODE -ne 0) { throw "Portable validation failed: $LASTEXITCODE" }
    if ((Get-Location).Path -ne $locationBefore -or (Get-Command ls).Definition -ne $lsBefore -or (Get-Command python).Source -ne $pythonBefore) {
        throw 'Parent shell state changed'
    }
    "PowerShell fallback verified: cwd, ls alias and python resolution unchanged." | Tee-Object -FilePath docs/validation/shell-results.txt
    "PowerShell version: $($PSVersionTable.PSVersion)" | Add-Content docs/validation/shell-results.txt
    git --version | Add-Content docs/validation/shell-results.txt
    foreach ($log in 'docs/validation/portable-results.txt','docs/validation/shell-results.txt') {
        $logText = Get-Content -Raw -LiteralPath $log
        Set-Content -Encoding utf8 -LiteralPath $log -Value $logText
    }
} finally {
    $env:PYTHONIOENCODING = $encodingBefore
}


