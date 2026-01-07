# Building the Calculator Executable

## Quick Build (Recommended)

### Option 1: Using the Batch File
Double-click `build_exe.bat` or run it from command prompt:
```cmd
build_exe.bat
```

### Option 2: Using the Python Script
```cmd
python build_exe.py
```

### Option 3: Manual Build
If the above don't work, run these commands manually:

1. Install PyInstaller:
   ```cmd
   python -m pip install pyinstaller
   ```

2. Build the executable:
   ```cmd
   python -m PyInstaller --onefile --windowed --name Calculator calculator.py
   ```

## After Building

The `Calculator.exe` file will be created in the `dist` folder. You can:
- Run it directly by double-clicking
- Copy it anywhere you want (it's a standalone executable)
- Share it with others (they don't need Python installed!)

## Troubleshooting

**If Python is not found:**
- Make sure Python is installed from [python.org](https://www.python.org/downloads/)
- During installation, check "Add Python to PATH"
- Or use the full path to Python: `C:\Python3x\python.exe -m pip install pyinstaller`

**If PyInstaller fails:**
- Try updating pip first: `python -m pip install --upgrade pip`
- Then install PyInstaller: `python -m pip install pyinstaller`

**If the executable doesn't run:**
- Make sure you're using the `--windowed` flag (no console window)
- Check Windows Defender isn't blocking it
- Try running from command prompt to see error messages
