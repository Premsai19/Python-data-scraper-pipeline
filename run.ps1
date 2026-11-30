# 1-Click Fast Launcher for PowerShell
Set-Location $PSScriptRoot
Write-Host "================================================================" -ForegroundColor Cyan
Write-Host "   Starting Python Data Scraper Pipeline & Dashboard..." -ForegroundColor Cyan
Write-Host "================================================================" -ForegroundColor Cyan

& ".\.venv\Scripts\python.exe" main.py --all

$reportPath = Join-Path $PSScriptRoot "reports_output\market_intelligence_report.html"
if (Test-Path $reportPath) {
    Write-Host "`n[SUCCESS] Opening visual dashboard in your browser..." -ForegroundColor Green
    Start-Process $reportPath
} else {
    Write-Host "`n[WARNING] Report file not found at $reportPath" -ForegroundColor Yellow
}
