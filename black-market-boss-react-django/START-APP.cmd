@echo off
cd /d "%~dp0"
if not exist "backend\.venv\Scripts\python.exe" (
  echo Please run SETUP.cmd first.
  pause
  exit /b 1
)
start "Black Market Boss - Django" cmd /k "cd /d "%~dp0backend" && .venv\Scripts\python.exe manage.py runserver 127.0.0.1:8001"
start "Black Market Boss - React" cmd /k "cd /d "%~dp0frontend" && npm run dev"
timeout /t 3 /nobreak >nul
start "" "http://127.0.0.1:5173"
