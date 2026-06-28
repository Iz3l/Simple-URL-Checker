@echo off
cls
echo ============================================
echo    CSC662 - URL SAFETY CHECKER
echo    One-Click Launcher
echo ============================================
echo.
echo Step 1: Checking Python...
python --version
if errorlevel 1 (
    echo ERROR: Python not found!
    pause
    exit
)

echo.
echo Step 2: Installing Flask if needed...
pip install flask --quiet

echo.
echo Step 3: Checking folder structure...
if not exist "templates" (
    echo ERROR: No templates folder!
    echo Create: templates\index.html
    pause
    exit
)

if not exist "templates\index.html" (
    echo ERROR: index.html not in templates folder!
    pause
    exit
)

echo.
echo ============================================
echo    STARTING APPLICATION...
echo ============================================
echo.
echo AFTER YOU SEE "Running on http://...":
echo.
echo 1. Open web browser
echo 2. Go to: http://localhost:5050
echo 3. Test the scanner
echo.
echo Press Ctrl+C to stop
echo ============================================
echo.
python app.py
pause