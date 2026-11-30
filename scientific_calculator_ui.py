import math
import ast
import tkinter as tk
from tkinter import ttk, messagebox

class ScientificCalculator:
    def __init__(self):
        self.history = []

    def add(self, a, b): return a + b
    def subtract(self, a, b): return a - b
    def multiply(self, a, b): return a * b
    def divide(self, a, b):
        if b == 0: 
            raise ValueError("Division by zero is not allowed!")
        return a / b
    def power(self, a, b): return a ** b
    def square_root(self, a):
        if a < 0: 
            raise ValueError("Cannot calculate square root of negative number!")
        return math.sqrt(a)
    def sin(self, a): return math.sin(math.radians(a))
    def cos(self, a): return math.cos(math.radians(a))
    def tan(self, a): return math.tan(math.radians(a))
    def log(self, a):
        if a <= 0: 
            raise ValueError("Logarithm requires a positive number!")
        return math.log10(a)
    def ln(self, a):
        if a <= 0: 
            raise ValueError("Ln requires a positive number!")
        return math.log(a)
    def factorial(self, a):
        if a < 0 or not float(a).is_integer():
            raise ValueError("Factorial requires a non-negative integer!")
        return math.factorial(int(a))

class CalculatorUI:
    BG = "#10131b"
    PANEL = "#191e2a"
    DISPLAY = "#222a38"
    TEXT = "#eef2ff"
    MUTED = "#98a3b8"
    ACCENT = "#7c9cff"
    BUTTON = "#252d3b"
    OP = "#36435a"
    DANGER = "#b94c5b"

    def __init__(self, root):
        self.root = root
        self.calc = ScientificCalculator()
        root.title("Scientific Calculator")
        root.geometry("480x700")
        root.minsize(420, 620)
        root.configure(bg=self.BG)
        self.expression = tk.StringVar()
        self.result = tk.StringVar(value="Ready")
        self._build()

    def _build(self):
        outer = tk.Frame(self.root, bg=self.BG, padx=20, pady=20)
        outer.pack(fill="both", expand=True)

        header = tk.Frame(outer, bg=self.BG)
        header.pack(fill="x", pady=(0, 14))
        tk.Label(header, text="SCIENTIFIC CALCULATOR", bg=self.BG, fg=self.TEXT,
                 font=("Segoe UI", 13, "bold")).pack(anchor="w")
        tk.Label(header, text="Precision • Simple • Powerful", bg=self.BG, fg=self.MUTED,
                 font=("Segoe UI", 9)).pack(anchor="w", pady=(4, 0))

        display = tk.Frame(outer, bg=self.DISPLAY, padx=16, pady=14)
        display.pack(fill="x", pady=(0, 14))
        self.entry = tk.Entry(display, textvariable=self.expression, bg=self.DISPLAY, fg=self.TEXT,
                             insertbackground=self.TEXT, relief="flat", font=("Segoe UI", 22),
                             justify="right")
        self.entry.pack(fill="x", ipady=12)
        self.entry.bind("<Return>", lambda e: self.calculate())
        tk.Label(display, textvariable=self.result, bg=self.DISPLAY, fg=self.ACCENT,
                 font=("Segoe UI", 14, "bold"), anchor="e").pack(fill="x", pady=(7, 0))

        scientific = [
            ("sin", "sin("), ("cos", "cos("), ("tan", "tan("), ("√", "sqrt("),
            ("log", "log("), ("ln", "ln("), ("x²", "**2"), ("xʸ", "**"),
            ("!", "fact("), ("π", "pi"), ("(", "("), (")", ")")
        ]
        grid = tk.Frame(outer, bg=self.BG)
        grid.pack(fill="x", pady=(0, 10))
        for i, (label, insert) in enumerate(scientific):
            r, c = divmod(i, 4)
            self._button(grid, label, lambda v=insert: self.insert(v), kind="scientific").grid(
                row=r, column=c, sticky="nsew", padx=4, pady=4)
        for c in range(4): grid.columnconfigure(c, weight=1)

        keys = [
            ("AC", "clear", "danger"), ("⌫", "back", "op"), ("%", "%", "op"), ("÷", "/", "op"),
            ("7", "7", "normal"), ("8", "8", "normal"), ("9", "9", "normal"), ("×", "*", "op"),
            ("4", "4", "normal"), ("5", "5", "normal"), ("6", "6", "normal"), ("−", "-", "op"),
            ("1", "1", "normal"), ("2", "2", "normal"), ("3", "3", "normal"), ("+", "+", "op"),
            ("±", "sign", "op"), ("0", "0", "normal"), (".", ".", "normal"), ("=", "equals", "accent")
        ]
        keypad = tk.Frame(outer, bg=self.BG)
        keypad.pack(fill="both", expand=True)
        for i, (label, value, kind) in enumerate(keys):
            r, c = divmod(i, 4)
            cmd = (self.calculate if value == "equals" else
                   self.clear if value == "clear" else
                   self.backspace if value == "back" else
                   self.toggle_sign if value == "sign" else
                   lambda v=value: self.insert(v))
            self._button(keypad, label, cmd, kind=kind).grid(
                row=r, column=c, sticky="nsew", padx=4, pady=4)
        for c in range(4): keypad.columnconfigure(c, weight=1)
        for r in range(5): keypad.rowconfigure(r, weight=1)

        bottom = tk.Frame(outer, bg=self.BG)
        bottom.pack(fill="x", pady=(12, 0))
        tk.Button(bottom, text="History", command=self.show_history, bg=self.PANEL, fg=self.TEXT,
                  relief="flat", font=("Segoe UI", 10), padx=14, pady=8).pack(side="left")
        tk.Button(bottom, text="Copy result", command=self.copy_result, bg=self.PANEL, fg=self.TEXT,
                  relief="flat", font=("Segoe UI", 10), padx=14, pady=8).pack(side="right")

    def _button(self, parent, label, command, kind="normal"):
        colors = {"normal": self.BUTTON, "op": self.OP, "scientific": self.PANEL,
                  "accent": self.ACCENT, "danger": self.DANGER}
        fg = "#10131b" if kind == "accent" else self.TEXT
        return tk.Button(parent, text=label, command=command, bg=colors.get(kind, self.BUTTON),
                        fg=fg, activebackground=colors.get(kind, self.BUTTON),
                        activeforeground=fg, relief="flat", bd=0, font=("Segoe UI", 12, "bold"),
                        padx=4, pady=10, cursor="hand2")

    def insert(self, value):
        self.entry.insert(tk.INSERT, value)
        self.entry.focus_set()

    def clear(self):
        self.expression.set("")
        self.result.set("Ready")

    def backspace(self):
        try:
            i = self.entry.index(tk.INSERT)
            self.entry.delete(max(0, i-1), i)
        except Exception:
            self.expression.set(self.expression.get()[:-1])

    def toggle_sign(self):
        s = self.expression.get()
        if s and s[0] == "-": self.expression.set(s[1:])
        else: self.expression.set("-" + s)

    def _safe_eval(self, text):
        text = text.replace("×", "*").replace("÷", "/").replace("−", "-")
        allowed = {
            "sin": self.calc.sin, "cos": self.calc.cos, "tan": self.calc.tan,
            "sqrt": self.calc.square_root, "log": self.calc.log, "ln": self.calc.ln,
            "fact": self.calc.factorial, "pi": math.pi, "e": math.e
        }
        node = ast.parse(text, mode="eval")
        def visit(n):
            if isinstance(n, ast.Expression): return visit(n.body)
            if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)): return n.value
            if isinstance(n, ast.Name) and n.id in allowed and not callable(allowed[n.id]): return allowed[n.id]
            if isinstance(n, ast.BinOp):
                a, b = visit(n.left), visit(n.right)
                if isinstance(n.op, ast.Add): return a + b
                if isinstance(n.op, ast.Sub): return a - b
                if isinstance(n.op, ast.Mult): return a * b
                if isinstance(n.op, ast.Div):
                    if b == 0: raise ValueError("Division by zero is not allowed!")
                    return a / b
                if isinstance(n.op, ast.Pow): return a ** b
                if isinstance(n.op, ast.Mod): return a % b
            if isinstance(n, ast.UnaryOp):
                v = visit(n.operand)
                if isinstance(n.op, ast.USub): return -v
                if isinstance(n.op, ast.UAdd): return v
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in allowed and callable(allowed[n.func.id]):
                if len(n.args) != 1: raise ValueError("Function expects one argument")
                return allowed[n.func.id](visit(n.args[0]))
            raise ValueError("Invalid expression")
        return visit(node)

    def calculate(self):
        expression = self.expression.get().strip()
        if not expression: return
        try:
            value = self._safe_eval(expression)
            if isinstance(value, float) and not math.isfinite(value):
                raise ValueError("Result is not finite")
            shown = f"{value:.12g}" if isinstance(value, float) else str(value)
            self.result.set("= " + shown)
            self.calc.history.append(f"{expression} = {shown}")
        except Exception as err:
            self.result.set("Error")
            messagebox.showerror("Calculation error", str(err))

    def show_history(self):
        win = tk.Toplevel(self.root)
        win.title("Calculation History")
        win.configure(bg=self.BG)
        win.geometry("380x420")
        tk.Label(win, text="Calculation History", bg=self.BG, fg=self.TEXT,
                 font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=16, pady=14)
        listbox = tk.Listbox(win, bg=self.PANEL, fg=self.TEXT, font=("Segoe UI", 11),
                            relief="flat", selectbackground=self.ACCENT)
        listbox.pack(fill="both", expand=True, padx=16, pady=(0, 12))
        for item in reversed(self.calc.history): listbox.insert("end", item)
        tk.Button(win, text="Clear history", command=lambda: self.clear_history(listbox),
                  bg=self.DANGER, fg="white", relief="flat", padx=12, pady=8).pack(pady=(0, 14))

    def clear_history(self, listbox):
        self.calc.history.clear()
        listbox.delete(0, "end")

    def copy_result(self):
        text = self.result.get().replace("= ", "")
        if text and text != "Ready" and text != "Error":
            self.root.clipboard_clear()
            self.root.clipboard_append(text)
            self.result.set("Copied: " + text)

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorUI(root)
    root.mainloop()
