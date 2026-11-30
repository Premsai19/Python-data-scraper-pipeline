# Push to GitHub PowerShell script
Set-Location $PSScriptRoot
Write-Host "================================================================" -ForegroundColor Cyan
Write-Host " Pushing python-data-scraper-pipeline to GitHub..." -ForegroundColor Cyan
Write-Host " Target: https://github.com/pranithreddykethidi/python-data-scraper-pipeline.git" -ForegroundColor Cyan
Write-Host "================================================================" -ForegroundColor Cyan

git push -u origin main

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n[SUCCESS] Repository pushed successfully to GitHub!" -ForegroundColor Green
    Write-Host "URL: https://github.com/pranithreddykethidi/python-data-scraper-pipeline" -ForegroundColor Green
} else {
    Write-Host "`n[NOTICE] If the repository does not exist on GitHub yet:" -ForegroundColor Yellow
    Write-Host "1. Create it at https://github.com/new with name 'python-data-scraper-pipeline'" -ForegroundColor Yellow
    Write-Host "2. Then re-run this script or 'git push -u origin main'." -ForegroundColor Yellow
}
