@echo off
title Python Data Pipeline ^& Dashboard Launcher
cd /d "%~dp0"
echo ================================================================
echo    Starting Python Data Scraper Pipeline ^& Dashboard...
echo ================================================================
call .venv\Scripts\activate.bat
python main.py --all
echo.
echo Launching visual analytics dashboard in your browser...
start "" "reports_output\market_intelligence_report.html"
echo.
echo [SUCCESS] Pipeline completed and dashboard opened!
pause
