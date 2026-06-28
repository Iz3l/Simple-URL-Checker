@echo off
echo Creating complete project structure for CSC662...
echo.

REM Create main project folder
if not exist "CSC662_URL_Verifier" mkdir "CSC662_URL_Verifier"
cd "CSC662_URL_Verifier"

REM Create subfolders
mkdir templates
mkdir static
mkdir docs
mkdir assets
mkdir backup

echo Folders created:
echo - CSC662_URL_Verifier
echo   |- templates/     (for HTML files)
echo   |- static/        (for CSS/images)
echo   |- docs/          (for report/poster)
echo   |- assets/        (for presentations)
echo   |- backup/        (for file backups)
echo.

REM Copy files if they exist in current directory
if exist "app.py" copy "app.py" .
if exist "index.html" copy "index.html" templates\

echo Structure ready!
echo.
echo Next steps:
echo 1. Place app.py in main folder
echo 2. Place index.html in templates folder
echo 3. Run install_and_run.bat
pause