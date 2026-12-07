# Push to GitHub PowerShell script
Set-Location $PSScriptRoot
Write-Host "================================================================" -ForegroundColor Cyan
Write-Host " Pushing Python-data-scraper-pipeline to GitHub..." -ForegroundColor Cyan
Write-Host " 1) origin : https://github.com/pranithreddykethidi/Python-data-scraper-pipeline.git" -ForegroundColor Cyan
Write-Host " 2) premsai: https://github.com/Premsai19/Python-data-scraper-pipeline.git" -ForegroundColor Cyan
Write-Host "================================================================" -ForegroundColor Cyan

git push -u origin main
$originOk = ($LASTEXITCODE -eq 0)

git push -u premsai main
$premsaiOk = ($LASTEXITCODE -eq 0)

if ($originOk -and $premsaiOk) {
    Write-Host "`n[SUCCESS] Repository pushed successfully to both GitHub accounts!" -ForegroundColor Green
    Write-Host "1) https://github.com/pranithreddykethidi/Python-data-scraper-pipeline" -ForegroundColor Green
    Write-Host "2) https://github.com/Premsai19/Python-data-scraper-pipeline" -ForegroundColor Green
} else {
    Write-Host "`n[NOTICE] If the repository does not exist on one of the GitHub accounts yet:" -ForegroundColor Yellow
    Write-Host "1. Sign into that account and create it at https://github.com/new as 'Python-data-scraper-pipeline'" -ForegroundColor Yellow
    Write-Host "2. Then re-run this script or 'git push -u premsai main'." -ForegroundColor Yellow
}
