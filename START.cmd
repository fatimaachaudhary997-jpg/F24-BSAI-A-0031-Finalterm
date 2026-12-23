@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  where py >nul 2>nul
  if errorlevel 1 (python -m venv .venv) else (py -3 -m venv .venv)
)
".venv\Scripts\python.exe" -m pip install -r requirements.txt || goto end
".venv\Scripts\python.exe" setup_lab.py
:end
pause
