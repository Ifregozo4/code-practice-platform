@echo off
title Code Practice Platform
cd /d "%~dp0"

echo ============================================
echo   Code Practice Platform
echo ============================================
echo.
echo Starting app...
echo When ready, open:  http://localhost:8501
echo Press Ctrl+C in this window to stop.
echo.

set "PYTHON=C:\Users\ifregozo\AppData\Local\Nova\Binaries\python\3.13.13\python.exe"

if not exist "%PYTHON%" (
    echo ERROR: Python not found at:
    echo   %PYTHON%
    echo.
    echo Trying "python" on PATH instead...
    set "PYTHON=python"
)

"%PYTHON%" -m streamlit run app.py --server.headless false

echo.
echo App stopped.
pause
