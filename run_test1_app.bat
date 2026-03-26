@echo off
setlocal

set "SCRIPT_DIR=%~dp0"
set "PYTHON_EXE=%SCRIPT_DIR%.venv\Scripts\python.exe"
set "APP_FILE=%SCRIPT_DIR%test1_app.py"

if not exist "%PYTHON_EXE%" (
    echo Missing virtual environment Python:
    echo %PYTHON_EXE%
    exit /b 1
)

if not exist "%APP_FILE%" (
    echo Missing app file:
    echo %APP_FILE%
    exit /b 1
)

"%PYTHON_EXE%" "%APP_FILE%"
exit /b %errorlevel%
