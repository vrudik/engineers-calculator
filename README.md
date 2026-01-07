# Engineer's Calculator

A comprehensive engineering and scientific calculator built with Python and tkinter.

## Features

### Basic Operations
- Addition (+), Subtraction (-), Multiplication (×), Division (÷)
- Modulo operation (mod)
- Percentage (%)
- Decimal number support
- Backspace (⌫) for editing

### Scientific Functions
- **Trigonometric Functions:**
  - sin, cos, tan
  - sin⁻¹, cos⁻¹, tan⁻¹ (inverse trigonometric)
  - Toggle between Degrees (DEG) and Radians (RAD) modes

- **Logarithmic Functions:**
  - log (base 10)
  - ln (natural logarithm)
  - eˣ (exponential)

- **Power Functions:**
  - x² (square)
  - x³ (cube)
  - xʸ (power)
  - √ (square root)
  - ∛ (cube root)
  - 1/x (reciprocal)

- **Special Functions:**
  - x! (factorial)
  - ± (toggle positive/negative)

### Constants
- π (Pi)
- e (Euler's number)

### Memory Functions
- **MC** - Memory Clear
- **MR** - Memory Recall
- **M+** - Memory Add
- **M-** - Memory Subtract
- **MS** - Memory Store

### User Interface
- Large, clear display
- Color-coded buttons by function type
- Mode indicator showing DEG/RAD and memory value
- Clean, modern design

## Requirements

- Python 3.x (tkinter comes pre-installed with Python)
- PyInstaller (for building executable

## How to Run

### Option 1: Run as Python Script

```bash
python calculator.py
```

### Option 2: Run as Executable (.exe)

The executable `Calculator.exe` is in the `dist` folder. Double-click to run!

**To rebuild the executable:**
```bash
python build_exe.py
```

## Usage Examples

### Basic Calculations
- `5 + 3 =` → 8
- `10 × 4 =` → 40
- `100 ÷ 25 =` → 4

### Scientific Functions
- Enter `30`, then click `sin` (in DEG mode) → 0.5
- Enter `2`, then click `x²` → 4
- Enter `16`, then click `√` → 4
- Enter `5`, then click `x!` → 120

### Memory Operations
1. Enter a number (e.g., `100`)
2. Click `MS` to store in memory
3. Enter another number (e.g., `50`)
4. Click `M+` to add to memory (memory = 150)
5. Click `MR` to recall the memory value

### Angle Mode
- Click `DEG/RAD` to toggle between Degrees and Radians
- Trigonometric functions use the current mode
- Inverse trigonometric functions return results in the current mode

## Button Color Guide

- **Red** - Clear functions (C, CE, ⌫)
- **Orange** - Basic operations (+, -, ×, ÷, mod, %)
- **Teal** - Trigonometric functions
- **Green** - Power and root functions
- **Purple** - Constants and memory functions
- **White** - Numbers and decimal point
- **Light Green** - Equals button

## Technical Details

- Built with Python 3.12 and tkinter
- Uses Python's `math` module for all scientific calculations
- Standalone executable (no Python needed to run)
- Window size: 500x650 pixels
