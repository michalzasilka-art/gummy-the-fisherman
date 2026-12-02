@echo off
rem Starts a small local web server for the game and opens it in your browser. Close this window to stop it.
cd /d "%~dp0"
where python >nul 2>nul
if %errorlevel%==0 (
  start "" "http://localhost:8091/gummy-fisherman-copy/"
  python -m http.server 8091 --bind 127.0.0.1
  goto :eof
)
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0serve.ps1" -Port 8091 -Start "/gummy-fisherman-copy/"
