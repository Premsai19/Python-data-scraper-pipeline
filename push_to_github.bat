@echo off
title Push Project to GitHub
cd /d "%~dp0"
echo ================================================================
echo   Pushing Python-data-scraper-pipeline to GitHub...
echo   1) origin : https://github.com/pranithreddykethidi/Python-data-scraper-pipeline.git
echo   2) premsai: https://github.com/Premsai19/Python-data-scraper-pipeline.git
echo ================================================================
echo.
git push -u origin main
set ORIGIN_ERR=%ERRORLEVEL%
echo.
git push -u premsai main
set PREMSAI_ERR=%ERRORLEVEL%

if %ORIGIN_ERR% EQU 0 if %PREMSAI_ERR% EQU 0 (
    echo.
    echo ================================================================
    echo [SUCCESS] Successfully pushed to both GitHub repositories!
    echo - https://github.com/pranithreddykethidi/Python-data-scraper-pipeline
    echo - https://github.com/Premsai19/Python-data-scraper-pipeline
    echo ================================================================
) else (
    echo.
    echo [NOTE] If a repository has not been created on GitHub yet:
    echo 1. Sign into the target GitHub account and go to https://github.com/new
    echo 2. Name it "Python-data-scraper-pipeline" ^(leave unchecked "Add README"^)
    echo 3. Click "Create repository"
    echo 4. Run this script again!
)
echo.
pause
