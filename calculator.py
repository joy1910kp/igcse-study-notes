"""A simple (non-scientific) calculator with a tkinter GUI.

Supports addition, subtraction, multiplication and division.
Run with:  python calculator.py

Keyboard works too: digits, . + - * /, Enter (=), Backspace, Esc (clear).
"""

import tkinter as tk


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

# Symbols shown on the buttons, mapped to the operator they stand for.
BUTTON_OPS = {"+": "+", "−": "-", "×": "*", "÷": "/"}


def format_number(x):
    """Show 5.0 as 5, but keep 2.5 as 2.5."""
    if x == int(x) and abs(x) < 1e15:
        return str(int(x))
    return str(round(x, 10))


class Calculator:
    """Calculator logic, kept separate from the window so it is easy to follow."""

    def __init__(self):
        self.clear()

    def clear(self):
        self.display = "0"          # what the screen shows
        self.stored = None          # first number, waiting for an operator
        self.operator = None        # pending operator: + - * /
        self.start_new = True       # next digit starts a new number
        self.error = False

    def press_digit(self, digit):
        if self.error:
            self.clear()
        if self.start_new or self.display == "0":
            self.display = digit
            self.start_new = False
        elif len(self.display) < 16:
            self.display += digit

    def press_point(self):
        if self.error:
            self.clear()
        if self.start_new:
            self.display = "0."
            self.start_new = False
        elif "." not in self.display:
            self.display += "."

    def backspace(self):
        if self.error or self.start_new:
            return
        self.display = self.display[:-1]
        if self.display in ("", "-"):
            self.display = "0"

    def toggle_sign(self):
        if self.error or self.display == "0":
            return
        if self.display.startswith("-"):
            self.display = self.display[1:]
        else:
            self.display = "-" + self.display

    def press_operator(self, op):
        if self.error:
            return
        # Chaining: 2 + 3 + ... works out 2 + 3 first.
        if self.operator is not None and not self.start_new:
            self.equals()
            if self.error:
                return
        self.stored = float(self.display)
        self.operator = op
        self.start_new = True

    def equals(self):
        if self.error or self.operator is None:
            return
        a = self.stored
        b = float(self.display)
        try:
            result = OPERATIONS[self.operator](a, b)
            self.display = format_number(result)
        except ZeroDivisionError as err:
            self.display = str(err)
            self.error = True
        self.stored = None
        self.operator = None
        self.start_new = True

    def history_text(self):
        """Small line above the display, e.g. '12 ×'."""
        if self.operator is None or self.stored is None:
            return ""
        symbol = {v: k for k, v in BUTTON_OPS.items()}[self.operator]
        return f"{format_number(self.stored)} {symbol}"


class CalculatorApp:
    BG = "#1e1e1e"
    DIGIT_BG = "#3a3a3a"
    OP_BG = "#ff9f0a"
    FUNC_BG = "#a5a5a5"
    FG = "#ffffff"

    def __init__(self, root):
        self.root = root
        self.calc = Calculator()

        root.title("Calculator")
        root.configure(bg=self.BG)
        root.resizable(False, False)

        self.history_var = tk.StringVar()
        self.display_var = tk.StringVar(value="0")

        tk.Label(root, textvariable=self.history_var, anchor="e",
                 bg=self.BG, fg="#9a9a9a", font=("Helvetica", 14),
                 padx=12).grid(row=0, column=0, columnspan=4, sticky="ew", pady=(10, 0))
        tk.Label(root, textvariable=self.display_var, anchor="e",
                 bg=self.BG, fg=self.FG, font=("Helvetica", 36),
                 padx=12).grid(row=1, column=0, columnspan=4, sticky="ew", pady=(0, 10))

        layout = [
            ["C", "⌫", "±", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "−"],
            ["1", "2", "3", "+"],
            ["0", ".", "="],
        ]
        for r, row in enumerate(layout, start=2):
            col = 0
            for label in row:
                span = 2 if label == "0" else 1
                self.make_button(label, r, col, span)
                col += span

        self.bind_keys()

    def make_button(self, label, row, col, span):
        if label in BUTTON_OPS or label == "=":
            bg = self.OP_BG
        elif label in ("C", "⌫", "±"):
            bg = self.FUNC_BG
        else:
            bg = self.DIGIT_BG
        fg = "#000000" if bg == self.FUNC_BG else self.FG

        btn = tk.Button(self.root, text=label, command=lambda: self.on_press(label),
                        bg=bg, fg=fg, activebackground=bg, activeforeground=fg,
                        font=("Helvetica", 20), relief="flat", bd=0,
                        width=4 * span + (span - 1), height=2)
        btn.grid(row=row, column=col, columnspan=span, padx=4, pady=4, sticky="nsew")

    def on_press(self, label):
        c = self.calc
        if label.isdigit():
            c.press_digit(label)
        elif label == ".":
            c.press_point()
        elif label in BUTTON_OPS:
            c.press_operator(BUTTON_OPS[label])
        elif label == "=":
            c.equals()
        elif label == "C":
            c.clear()
        elif label == "⌫":
            c.backspace()
        elif label == "±":
            c.toggle_sign()
        self.refresh()

    def refresh(self):
        self.display_var.set(self.calc.display)
        self.history_var.set(self.calc.history_text())

    def bind_keys(self):
        keys = {"+": "+", "-": "−", "*": "×", "/": "÷", ".": ".",
                "=": "=", "Return": "=", "KP_Enter": "=",
                "BackSpace": "⌫", "Escape": "C"}

        def on_key(event):
            if event.char and event.char.isdigit():
                self.on_press(event.char)
            elif event.char in keys:
                self.on_press(keys[event.char])
            elif event.keysym in keys:
                self.on_press(keys[event.keysym])

        self.root.bind("<Key>", on_key)


def main():
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
