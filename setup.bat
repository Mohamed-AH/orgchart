@echo off
REM BT Org Chart Generator - Setup Script for Windows

echo =========================================
echo   BT Org Chart Generator Setup
echo =========================================
echo.

REM Check Python version
echo Checking Python version...
python --version
if errorlevel 1 (
    echo Error: Python not found. Please install Python 3.7 or higher.
    pause
    exit /b 1
)
echo.

REM Create virtual environment
echo Creating virtual environment...
if not exist "venv" (
    python -m venv venv
    echo Virtual environment created
) else (
    echo Virtual environment already exists
)
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo Virtual environment activated
echo.

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip >nul 2>&1
echo pip upgraded
echo.

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt
echo Dependencies installed
echo.

REM Copy .env.example if .env doesn't exist
if not exist ".env" (
    echo Creating .env file from template...
    copy .env.example .env
    echo .env file created
    echo.
    echo WARNING: Edit .env file with your settings
) else (
    echo .env file already exists
)
echo.

REM Create outputs directory
if not exist "outputs" (
    echo Creating outputs directory...
    mkdir outputs
    echo outputs directory created
) else (
    echo outputs directory already exists
)
echo.

REM Check for credentials
if not exist "credentials.json" (
    echo WARNING: credentials.json not found
    echo.
    echo Next steps:
    echo 1. Go to: https://console.cloud.google.com
    echo 2. Create/select a project
    echo 3. Enable Google Sheets API
    echo 4. Create Service Account credentials
    echo 5. Download JSON and save as 'credentials.json'
    echo 6. Share your Google Sheet with the service account email
    echo.
) else (
    echo credentials.json found
    echo.
)

echo =========================================
echo   Setup Complete!
echo =========================================
echo.
echo Next steps:
echo 1. Edit .env with your spreadsheet name
echo 2. Get credentials.json from Google Cloud Console (if not done)
echo 3. Run: python verify_setup.py
echo 4. Run: python generate_orgchart.py
echo.
echo To activate the virtual environment in future:
echo   venv\Scripts\activate.bat
echo.
pause
