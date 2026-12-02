Set-Location $PSScriptRoot

git add -A

if ($LASTEXITCODE -ne 0) {
    exit 1
}

git diff --cached --quiet

if ($LASTEXITCODE -eq 0) {
    exit 0
}

$time = Get-Date -Format "yyyy-MM-dd HH:mm:ss"

git commit -m "Auto update: $time"

if ($LASTEXITCODE -ne 0) {
    exit 1
}

git push
