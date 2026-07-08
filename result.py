import tkinter as tk
from tkinter import messagebox
import math

class ScientificCalculator:
    def __init__(self, window):
        self.window = window
        self.window.title("Dave Pro Python Calc")
        self.window.geometry("400x600")
        self.window.resizable(True, True)
        self.window.configure(bg="#2c3e50")

        # Display screen
        self.equation = ""
        self.display_var = tk.StringVar()
        
        display_frame = tk.Frame(self.window, bg="#2c3e50")
        display_frame.pack(expand=True, fill="both")

        self.display = tk.Entry(
            display_frame, textvariable=self.display_var, font=("Courier New", 28, "bold"),
            bg="#34495e", fg="#ecf0f1", borderwidth=0, justify="right"
        )
        self.display.pack(expand=True, fill="both", padx=10, pady=20)

        # Button definitions: Label, Row, Column, Span (Optional)
        buttons = [
            ('C', 1, 0), ('DEL', 1, 1), ('(', 1, 2), (')', 1, 3), ('/', 1, 4),
            ('sin', 2, 0), ('7', 2, 1), ('8', 2, 2), ('9', 2, 3), ('*', 2, 4),
            ('cos', 3, 0), ('4', 3, 1), ('5', 3, 2), ('6', 3, 3), ('-', 3, 4),
            ('tan', 4, 0), ('1', 4, 1), ('2', 4, 2), ('3', 4, 3), ('+', 4, 4),
            ('log', 5, 0), ('0', 5, 1), ('.', 5, 2), ('^', 5, 3), ('=', 5, 4),
            ('sqrt', 6, 0), ('pi', 6, 1), ('e', 6, 2), ('RAD', 6, 3), ('DEG', 6, 4)
        ]

        btn_frame = tk.Frame(self.window, bg="#2c3e50")
        btn_frame.pack(expand=True, fill="both")

        for (text, row, col) in buttons:
            self.create_button(text, row, col, btn_frame)

    def create_button(self, text, row, col, frame):
        # Color styling
        if text == '=': bg_color, fg_color = "#e67e22", "#ffffff"
        elif text in ['C', 'DEL']: bg_color, fg_color = "#e74c3c", "#ffffff"
        elif not text.isdigit() and text != '.': bg_color, fg_color = "#95a5a6", "#2c3e50"
        else: bg_color, fg_color = "#ecf0f1", "#2c3e50"

        button = tk.Button(
            frame, text=text, font=("Arial", 14, "bold"),
            bg=bg_color, fg=fg_color, relief="flat",
            command=lambda: self.on_click(text)
        )
        button.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
        frame.grid_columnconfigure(col, weight=1)
        frame.grid_rowconfigure(row, weight=1)

    def on_click(self, char):
        current_text = self.display_var.get()

        if char == 'C':
            self.display_var.set("")
        elif char == 'DEL':
            self.display_var.set(current_text[:-1])
        elif char == '=':
            try:
                # Replace visual operators with Python syntax
                expr = current_text.replace('^', '**').replace('pi', str(math.pi)).replace('e', str(math.e))
                # Using eval with a limited scope for safety
                result = eval(expr, {"__builtins__": None}, {
                    "sin": lambda x: math.sin(math.radians(x)),
                    "cos": lambda x: math.cos(math.radians(x)),
                    "tan": lambda x: math.tan(math.radians(x)),
                    "log": math.log10,
                    "sqrt": math.sqrt
                })
                self.display_var.set(round(result, 8))
            except Exception:
                messagebox.showerror("Error", "Invalid Expression")
                self.display_var.set("")
        elif char in ['sin', 'cos', 'tan', 'log', 'sqrt']:
            self.display_var.set(current_text + f"{char}(")
        elif char == '^':
            self.display_var.set(current_text + "**")
        else:
            self.display_var.set(current_text + str(char))

if __name__ == "__main__":
    root = tk.Tk()
    app = ScientificCalculator(root)
    root.mainloop()