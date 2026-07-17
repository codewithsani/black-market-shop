@echo off
setlocal
cd /d "%~dp0"
echo [1/4] Creating Python environment...
py -m venv backend\.venv
if errorlevel 1 goto :error
echo [2/4] Installing Django dependencies...
backend\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
if errorlevel 1 goto :error
echo [3/4] Installing React dependencies...
cd frontend
call npm install
if errorlevel 1 goto :error
cd ..
echo [4/4] Creating database and demo records...
backend\.venv\Scripts\python.exe backend\manage.py migrate
backend\.venv\Scripts\python.exe backend\manage.py seed_demo
if errorlevel 1 goto :error
echo.
echo Setup complete. Run START-APP.cmd next.
pause
exit /b 0
:error
echo.
echo Setup failed. Verify Python 3.12+ and Node.js 20+ are installed.
pause
exit /b 1
