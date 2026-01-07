"""
Build script to create Windows executable from calculator.py
Run this script to build the .exe file
"""
import subprocess
import sys
import os

def install_pyinstaller():
    """Install PyInstaller if not already installed"""
    try:
        import PyInstaller
        print("PyInstaller is already installed.")
    except ImportError:
        print("Installing PyInstaller...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])

def build_exe():
    """Build the executable using PyInstaller"""
    print("Building executable...")
    
    # PyInstaller command
    # --onefile: Create a single executable file
    # --windowed: No console window (GUI only)
    # --name: Name of the executable
    # --icon: Optional icon file (if you have one)
    cmd = [
        "pyinstaller",
        "--onefile",
        "--windowed",
        "--name", "Calculator",
        "calculator.py"
    ]
    
    subprocess.check_call(cmd)
    print("\nBuild complete!")
    print("The executable 'Calculator.exe' is in the 'dist' folder.")

if __name__ == "__main__":
    try:
        install_pyinstaller()
        build_exe()
    except Exception as e:
        print(f"Error: {e}")
        input("Press Enter to exit...")
