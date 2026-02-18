@echo off
title GoldVision Trading Bot

echo ===============================
echo   Starting GoldVision System
echo ===============================

cd /d C:\Projects\GoldVision

REM Create venv if missing
if not exist venv (
    python -m venv venv
)

call venv\Scripts\activate

pip install -r requirements.txt

echo Starting backend...
start cmd /k "cd /d C:\Projects\GoldVision && call venv\Scripts\activate && uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload"

timeout /t 3 >nul

echo Starting frontend...
start cmd /k "cd /d C:\Projects\GoldVision\frontend && python -m http.server 5500"

timeout /t 2 >nul

start http://localhost:5500/dashboard.html

pause
