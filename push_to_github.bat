@echo off
title Push Project to GitHub
cd /d "%~dp0"
echo ================================================================
echo   Pushing python-data-scraper-pipeline to GitHub...
echo   Target: https://github.com/pranithreddykethidi/python-data-scraper-pipeline.git
echo ================================================================
echo.
git push -u origin main
if %ERRORLEVEL% EQU 0 (
    echo.
    echo ================================================================
    echo [SUCCESS] Successfully pushed to GitHub!
    echo View repo: https://github.com/pranithreddykethidi/python-data-scraper-pipeline
    echo ================================================================
) else (
    echo.
    echo [NOTE] If you haven't created the repository on GitHub yet:
    echo 1. Go to https://github.com/new
    echo 2. Name it "python-data-scraper-pipeline" (leave unchecked "Add README")
    echo 3. Click "Create repository"
    echo 4. Run this script again!
)
echo.
pause
