import tkinter as tk
import math

class EngineersCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Engineer's Calculator")
        self.root.geometry("500x650")
        self.root.resizable(False, False)
        
        # Calculator state
        self.current = "0"
        self.memory = 0
        self.angle_mode = "DEG"  # DEG or RAD
        self.input_value = True
        self.result = False
        
        # Create UI
        self.create_display()
        self.create_mode_indicator()
        self.create_buttons()
        
    def create_display(self):
        """Create the display frame"""
        frame = tk.Frame(self.root, height=80, bg='#2c3e50')
        frame.pack(expand=True, fill='both', padx=5, pady=5)
        
        self.display = tk.Label(
            frame,
            text=self.current,
            anchor='e',
            bg='#2c3e50',
            fg='#ecf0f1',
            padx=20,
            font=('Arial', 28, 'bold'),
            wraplength=480
        )
        self.display.pack(expand=True, fill='both')
        return frame
    
    def create_mode_indicator(self):
        """Create mode indicator (DEG/RAD, Memory)"""
        frame = tk.Frame(self.root, height=30, bg='#34495e')
        frame.pack(fill='x', padx=5)
        
        self.mode_label = tk.Label(
            frame,
            text=f"Mode: {self.angle_mode} | Memory: {self.memory:.2f}",
            bg='#34495e',
            fg='#ecf0f1',
            font=('Arial', 10)
        )
        self.mode_label.pack(side='left', padx=10)
        return frame
    
    def create_buttons(self):
        """Create button frame"""
        frame = tk.Frame(self.root)
        frame.pack(expand=True, fill='both', padx=5, pady=5)
        
        # Configure grid
        for i in range(8):
            frame.rowconfigure(i, weight=1)
        for i in range(6):
            frame.columnconfigure(i, weight=1)
        
        self.buttons_frame = frame
        self.setup_buttons()
    
    def create_button(self, text, row, col, command, width=1, height=1, bg='#ecf0f1', fg='#2c3e50', font_size=12):
        """Create a button"""
        button = tk.Button(
            self.buttons_frame,
            text=text,
            command=command,
            font=('Arial', font_size, 'bold'),
            bg=bg,
            fg=fg,
            relief='raised',
            borderwidth=2,
            activebackground='#bdc3c7'
        )
        button.grid(row=row, column=col, columnspan=width, rowspan=height, sticky='nsew', padx=2, pady=2)
        return button
    
    def update_display(self, value):
        """Update display with formatted value"""
        if isinstance(value, (int, float)):
            if value == int(value):
                self.current = str(int(value))
            else:
                # Format to avoid too many decimal places
                self.current = f"{value:.10f}".rstrip('0').rstrip('.')
        else:
            self.current = str(value)
        
        # Limit display length
        if len(self.current) > 20:
            try:
                num = float(self.current)
                self.current = f"{num:.10e}"
            except:
                self.current = self.current[:20]
        
        self.display['text'] = self.current
        self.update_mode_indicator()
    
    def update_mode_indicator(self):
        """Update mode indicator"""
        self.mode_label['text'] = f"Mode: {self.angle_mode} | Memory: {self.memory:.2f}"
    
    def add_to_display(self, value):
        """Add character to display"""
        self.result = False
        if self.input_value:
            self.current = str(value)
            self.input_value = False
        else:
            if value == '.' and '.' in self.current:
                return
            self.current += str(value)
        self.update_display(self.current)
    
    def clear_all(self):
        """Clear everything"""
        self.current = "0"
        self.input_value = True
        self.result = False
        self.update_display(self.current)
    
    def clear_entry(self):
        """Clear current entry"""
        self.current = "0"
        self.input_value = True
        self.update_display(self.current)
    
    def backspace(self):
        """Delete last character"""
        if len(self.current) > 1 and not self.input_value:
            self.current = self.current[:-1]
        else:
            self.current = "0"
            self.input_value = True
        self.update_display(self.current)
    
    def get_value(self):
        """Get current numeric value"""
        try:
            return float(self.current)
        except:
            return 0
    
    def set_value(self, value):
        """Set display value"""
        self.update_display(value)
        self.input_value = True
        self.result = True
    
    # Scientific Functions
    def sin(self):
        """Sine function"""
        val = self.get_value()
        if self.angle_mode == "DEG":
            val = math.radians(val)
        result = math.sin(val)
        self.set_value(result)
    
    def cos(self):
        """Cosine function"""
        val = self.get_value()
        if self.angle_mode == "DEG":
            val = math.radians(val)
        result = math.cos(val)
        self.set_value(result)
    
    def tan(self):
        """Tangent function"""
        val = self.get_value()
        if self.angle_mode == "DEG":
            val = math.radians(val)
        result = math.tan(val)
        self.set_value(result)
    
    def asin(self):
        """Arc sine function"""
        val = self.get_value()
        if abs(val) > 1:
            self.set_value("Error")
            return
        result = math.asin(val)
        if self.angle_mode == "DEG":
            result = math.degrees(result)
        self.set_value(result)
    
    def acos(self):
        """Arc cosine function"""
        val = self.get_value()
        if abs(val) > 1:
            self.set_value("Error")
            return
        result = math.acos(val)
        if self.angle_mode == "DEG":
            result = math.degrees(result)
        self.set_value(result)
    
    def atan(self):
        """Arc tangent function"""
        val = self.get_value()
        result = math.atan(val)
        if self.angle_mode == "DEG":
            result = math.degrees(result)
        self.set_value(result)
    
    def log(self):
        """Logarithm base 10"""
        val = self.get_value()
        if val <= 0:
            self.set_value("Error")
            return
        result = math.log10(val)
        self.set_value(result)
    
    def ln(self):
        """Natural logarithm"""
        val = self.get_value()
        if val <= 0:
            self.set_value("Error")
            return
        result = math.log(val)
        self.set_value(result)
    
    def exp(self):
        """e to the power of x"""
        val = self.get_value()
        result = math.exp(val)
        self.set_value(result)
    
    
    def sqrt(self):
        """Square root"""
        val = self.get_value()
        if val < 0:
            self.set_value("Error")
            return
        result = math.sqrt(val)
        self.set_value(result)
    
    def cbrt(self):
        """Cube root"""
        val = self.get_value()
        result = val ** (1/3)
        self.set_value(result)
    
    def square(self):
        """Square"""
        val = self.get_value()
        result = val ** 2
        self.set_value(result)
    
    def cube(self):
        """Cube"""
        val = self.get_value()
        result = val ** 3
        self.set_value(result)
    
    def factorial(self):
        """Factorial"""
        val = self.get_value()
        if val < 0 or val != int(val):
            self.set_value("Error")
            return
        result = math.factorial(int(val))
        self.set_value(result)
    
    def pi(self):
        """Pi constant"""
        self.set_value(math.pi)
    
    def e(self):
        """Euler's number"""
        self.set_value(math.e)
    
    def reciprocal(self):
        """1/x"""
        val = self.get_value()
        if val == 0:
            self.set_value("Error")
            return
        result = 1 / val
        self.set_value(result)
    
    def percent(self):
        """Percentage"""
        val = self.get_value()
        result = val / 100
        self.set_value(result)
    
    def toggle_sign(self):
        """Toggle positive/negative"""
        val = self.get_value()
        self.set_value(-val)
    
    # Memory Functions
    def memory_clear(self):
        """Clear memory"""
        self.memory = 0
        self.update_mode_indicator()
    
    def memory_recall(self):
        """Recall from memory"""
        self.set_value(self.memory)
    
    def memory_add(self):
        """Add to memory"""
        self.memory += self.get_value()
        self.update_mode_indicator()
    
    def memory_subtract(self):
        """Subtract from memory"""
        self.memory -= self.get_value()
        self.update_mode_indicator()
    
    def memory_store(self):
        """Store to memory"""
        self.memory = self.get_value()
        self.update_mode_indicator()
    
    # Angle Mode
    def toggle_angle_mode(self):
        """Toggle between DEG and RAD"""
        self.angle_mode = "RAD" if self.angle_mode == "DEG" else "DEG"
        self.update_mode_indicator()
    
    # Basic Operations
    def operation(self, op):
        """Set operation"""
        val = self.get_value()
        self.total = val
        self.op = op
        self.input_value = True
        self.result = False
    
    def calculate(self):
        """Perform calculation"""
        if hasattr(self, 'op') and hasattr(self, 'total'):
            val = self.get_value()
            if self.op == "add":
                result = self.total + val
            elif self.op == "sub":
                result = self.total - val
            elif self.op == "multi":
                result = self.total * val
            elif self.op == "divide":
                if val == 0:
                    self.set_value("Error")
                    return
                result = self.total / val
            elif self.op == "mod":
                if val == 0:
                    self.set_value("Error")
                    return
                result = self.total % val
            elif self.op == "power":
                result = self.total ** val
            else:
                result = val
            if hasattr(self, 'op'):
                delattr(self, 'op')
            self.set_value(result)
    
    def setup_buttons(self):
        """Setup all calculator buttons"""
        # Row 0: Mode, Memory, Clear
        self.create_button("DEG/RAD", 0, 0, self.toggle_angle_mode, 1, 1, '#3498db', '#ffffff', 10)
        self.create_button("MC", 0, 1, self.memory_clear, 1, 1, '#9b59b6', '#ffffff', 10)
        self.create_button("MR", 0, 2, self.memory_recall, 1, 1, '#9b59b6', '#ffffff', 10)
        self.create_button("M+", 0, 3, self.memory_add, 1, 1, '#9b59b6', '#ffffff', 10)
        self.create_button("M-", 0, 4, self.memory_subtract, 1, 1, '#9b59b6', '#ffffff', 10)
        self.create_button("MS", 0, 5, self.memory_store, 1, 1, '#9b59b6', '#ffffff', 10)
        
        # Row 1: Scientific functions
        self.create_button("sin", 1, 0, self.sin, 1, 1, '#16a085', '#ffffff', 10)
        self.create_button("cos", 1, 1, self.cos, 1, 1, '#16a085', '#ffffff', 10)
        self.create_button("tan", 1, 2, self.tan, 1, 1, '#16a085', '#ffffff', 10)
        self.create_button("C", 1, 3, self.clear_all, 1, 1, '#e74c3c', '#ffffff', 12)
        self.create_button("CE", 1, 4, self.clear_entry, 1, 1, '#e74c3c', '#ffffff', 12)
        self.create_button("⌫", 1, 5, self.backspace, 1, 1, '#e74c3c', '#ffffff', 12)
        
        # Row 2: Inverse trig and log
        self.create_button("sin⁻¹", 2, 0, self.asin, 1, 1, '#16a085', '#ffffff', 9)
        self.create_button("cos⁻¹", 2, 1, self.acos, 1, 1, '#16a085', '#ffffff', 9)
        self.create_button("tan⁻¹", 2, 2, self.atan, 1, 1, '#16a085', '#ffffff', 9)
        self.create_button("÷", 2, 3, lambda: self.operation("divide"), 1, 1, '#f39c12', '#ffffff', 14)
        self.create_button("×", 2, 4, lambda: self.operation("multi"), 1, 1, '#f39c12', '#ffffff', 14)
        self.create_button("x²", 2, 5, self.square, 1, 1, '#27ae60', '#ffffff', 10)
        
        # Row 3: Logarithms and powers
        self.create_button("log", 3, 0, self.log, 1, 1, '#16a085', '#ffffff', 10)
        self.create_button("ln", 3, 1, self.ln, 1, 1, '#16a085', '#ffffff', 10)
        self.create_button("eˣ", 3, 2, self.exp, 1, 1, '#16a085', '#ffffff', 10)
        self.create_button("7", 3, 3, lambda: self.add_to_display(7), 1, 1, '#ecf0f1', '#2c3e50', 14)
        self.create_button("8", 3, 4, lambda: self.add_to_display(8), 1, 1, '#ecf0f1', '#2c3e50', 14)
        self.create_button("9", 3, 5, lambda: self.add_to_display(9), 1, 1, '#ecf0f1', '#2c3e50', 14)
        
        # Row 4: Roots and constants
        self.create_button("√", 4, 0, self.sqrt, 1, 1, '#27ae60', '#ffffff', 14)
        self.create_button("∛", 4, 1, self.cbrt, 1, 1, '#27ae60', '#ffffff', 14)
        self.create_button("x³", 4, 2, self.cube, 1, 1, '#27ae60', '#ffffff', 10)
        self.create_button("4", 4, 3, lambda: self.add_to_display(4), 1, 1, '#ecf0f1', '#2c3e50', 14)
        self.create_button("5", 4, 4, lambda: self.add_to_display(5), 1, 1, '#ecf0f1', '#2c3e50', 14)
        self.create_button("6", 4, 5, lambda: self.add_to_display(6), 1, 1, '#ecf0f1', '#2c3e50', 14)
        
        # Row 5: Constants and special functions
        self.create_button("π", 5, 0, self.pi, 1, 1, '#8e44ad', '#ffffff', 14)
        self.create_button("e", 5, 1, self.e, 1, 1, '#8e44ad', '#ffffff', 14)
        self.create_button("x!", 5, 2, self.factorial, 1, 1, '#27ae60', '#ffffff', 10)
        self.create_button("1", 5, 3, lambda: self.add_to_display(1), 1, 1, '#ecf0f1', '#2c3e50', 14)
        self.create_button("2", 5, 4, lambda: self.add_to_display(2), 1, 1, '#ecf0f1', '#2c3e50', 14)
        self.create_button("3", 5, 5, lambda: self.add_to_display(3), 1, 1, '#ecf0f1', '#2c3e50', 14)
        
        # Row 6: Power and operations
        self.create_button("xʸ", 6, 0, lambda: self.operation("power"), 1, 1, '#f39c12', '#ffffff', 10)
        self.create_button("1/x", 6, 1, self.reciprocal, 1, 1, '#27ae60', '#ffffff', 10)
        self.create_button("±", 6, 2, self.toggle_sign, 1, 1, '#ecf0f1', '#2c3e50', 14)
        self.create_button("-", 6, 3, lambda: self.operation("sub"), 1, 1, '#f39c12', '#ffffff', 14)
        self.create_button("+", 6, 4, lambda: self.operation("add"), 1, 1, '#f39c12', '#ffffff', 14)
        self.create_button("=", 6, 5, self.calculate, 1, 2, '#2ecc71', '#ffffff', 16)
        
        # Row 7: Numbers and decimal
        self.create_button("0", 7, 0, lambda: self.add_to_display(0), 2, 1, '#ecf0f1', '#2c3e50', 14)
        self.create_button(".", 7, 2, lambda: self.add_to_display("."), 1, 1, '#ecf0f1', '#2c3e50', 14)
        self.create_button("%", 7, 3, self.percent, 1, 1, '#f39c12', '#ffffff', 12)
        self.create_button("mod", 7, 4, lambda: self.operation("mod"), 1, 1, '#f39c12', '#ffffff', 10)

if __name__ == "__main__":
    root = tk.Tk()
    calc = EngineersCalculator(root)
    root.mainloop()
