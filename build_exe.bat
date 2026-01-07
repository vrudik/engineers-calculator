@echo off
echo ========================================
echo Calculator Executable Builder
echo ========================================
echo.

echo Step 1: Installing PyInstaller...
python -m pip install pyinstaller
if errorlevel 1 (
    echo.
    echo ERROR: Failed to install PyInstaller.
    echo Make sure Python is installed and in your PATH.
    pause
    exit /b 1
)

echo.
echo Step 2: Building executable...
python -m PyInstaller --onefile --windowed --name Calculator calculator.py
if errorlevel 1 (
    echo.
    echo ERROR: Build failed.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Build complete!
echo ========================================
echo The executable 'Calculator.exe' is in the 'dist' folder.
echo.
pause
