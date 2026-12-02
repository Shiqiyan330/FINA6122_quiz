@echo off
cd /d "%~dp0"
git -c safe.directory=* push -u origin main
echo.
pause
