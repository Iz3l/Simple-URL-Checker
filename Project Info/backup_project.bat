@echo off
title Project Backup Tool
color 0C

set timestamp=%date:~10,4%%date:~4,2%%date:~7,2%_%time:~0,2%%time:~3,2%
set backup_folder=Backup_%timestamp%

echo Creating backup of your project...
echo Backup folder: %backup_folder%
echo.

REM Create backup folder
mkdir "%backup_folder%"

REM Copy all files
xcopy /E /I /Y . "%backup_folder%\"

echo.
echo ============================================
echo BACKUP COMPLETE!
echo.
echo Files backed up to: %backup_folder%
echo Date: %date% %time%
echo.
echo This backup includes:
echo - All Python files
echo - HTML templates
echo - Batch files
echo - Documentation
echo ============================================
echo.
pause