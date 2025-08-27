@echo off
title Web Scraper Pro - Launcher
color 0A

echo.
echo ========================================
echo    Web Scraper Pro - Launcher
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://python.org
    echo.
    pause
    exit /b 1
)

echo Python found! Checking dependencies...
echo.

REM Install dependencies if needed
echo Installing required packages...
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo WARNING: Some dependencies failed to install
    echo The application may not work properly
    echo.
    pause
)

echo.
echo Starting Web Scraper Pro...
echo.

REM Run the application
python web_scraper_gui.py

if errorlevel 1 (
    echo.
    echo ERROR: Application failed to start
    echo Check the error messages above
    echo.
    pause
)

echo.
echo Application closed.
pause
