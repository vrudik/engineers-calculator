"""
Script to find Python and build the executable
"""
import os
import sys
import subprocess
import shutil

def find_python():
    """Try to find Python executable"""
    # Check common locations
    common_paths = [
        r"C:\Python3*\python.exe",
        r"C:\Program Files\Python3*\python.exe",
        r"C:\Program Files (x86)\Python3*\python.exe",
        os.path.expanduser(r"~\AppData\Local\Programs\Python\Python3*\python.exe"),
        r"C:\Users\*\AppData\Local\Programs\Python\Python3*\python.exe",
    ]
    
    # Also check if python is in PATH via shutil
    python_exe = shutil.which("python")
    if python_exe and os.path.exists(python_exe):
        return python_exe
    
    python3_exe = shutil.which("python3")
    if python3_exe and os.path.exists(python3_exe):
        return python3_exe
    
    # Try sys.executable (if we're running this script with Python)
    if sys.executable and os.path.exists(sys.executable):
        return sys.executable
    
    return None

def main():
    print("=" * 50)
    print("Calculator Executable Builder")
    print("=" * 50)
    print()
    
    # Find Python
    python_exe = find_python()
    
    if not python_exe:
        print("ERROR: Python not found!")
        print()
        print("Please install Python from https://www.python.org/downloads/")
        print("Make sure to check 'Add Python to PATH' during installation.")
        print()
        input("Press Enter to exit...")
        return
    
    print(f"Found Python at: {python_exe}")
    print()
    
    # Check Python version
    try:
        result = subprocess.run([python_exe, "--version"], capture_output=True, text=True)
        print(f"Python version: {result.stdout.strip()}")
    except:
        print("Could not determine Python version")
    
    print()
    print("Step 1: Installing PyInstaller...")
    try:
        subprocess.check_call([python_exe, "-m", "pip", "install", "pyinstaller"])
        print("PyInstaller installed successfully!")
    except Exception as e:
        print(f"ERROR installing PyInstaller: {e}")
        input("Press Enter to exit...")
        return
    
    print()
    print("Step 2: Building executable...")
    try:
        # Change to script directory
        script_dir = os.path.dirname(os.path.abspath(__file__))
        os.chdir(script_dir)
        
        # Build with PyInstaller
        subprocess.check_call([
            python_exe, "-m", "PyInstaller",
            "--onefile",
            "--windowed",
            "--name", "Calculator",
            "calculator.py"
        ])
        
        print()
        print("=" * 50)
        print("Build complete!")
        print("=" * 50)
        print()
        print("The executable 'Calculator.exe' is in the 'dist' folder.")
        print(f"Full path: {os.path.join(script_dir, 'dist', 'Calculator.exe')}")
        
    except Exception as e:
        print(f"ERROR building executable: {e}")
        input("Press Enter to exit...")
        return
    
    print()
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()
