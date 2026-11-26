@echo off
cd /d "%~dp0"
echo ========================================================
echo Starting Hare Krishna Mandir Guwahati Local Website
echo URL: http://localhost:8000
echo ========================================================
start http://localhost:8000
python -m http.server 8000
pause
