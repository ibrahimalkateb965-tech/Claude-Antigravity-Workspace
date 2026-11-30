@echo off
powershell.exe -NoProfile -File "%~dp0setup_one_click.ps1" %*
exit /b %ERRORLEVEL%
