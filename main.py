"""Simple Calculator Application.

A lightweight tkinter calculator with proper arithmetic operator
precedence (×÷ before +-), keyboard support, and calculation history.

Architecture: Display → Controller → Parser → Engine → Validation
No eval() — safe expression parsing via Shunting Yard + RPN.
"""

import tkinter as tk

from src.display.display import DisplayManager
from src.input.input import InputHandler
from src.validation.validation import Validator
from src.engine.engine import CalculatorEngine
from src.history.history import HistoryManager

# ── button layout and styling ──────────────────────────────────

LAYOUT = [
    ('7', '8', '9', '÷'),
    ('4', '5', '6', '×'),
    ('1', '2', '3', '-'),
    ('.', '0', '=', '+'),
    ('C', 'DEL', '%'),
]

COLORS = {
    '÷': '#ffa726', '×': '#ffa726',
    '-': '#ffa726', '+': '#ffa726',
    '=': '#42a5f5',
    'C': '#ef5350', 'DEL': '#ef5350',
}


def _make_button(parent, text, row, col, command):
    """Create a styled calculator button."""
    bg = COLORS.get(text, '#ffffff')
    btn = tk.Button(
        parent, text=text, font=('Segoe UI', 14),
        width=4, height=1, bd=1, relief='raised',
        bg=bg, activebackground='#e0e0e0',
        cursor='hand2', command=command,
    )
    btn.grid(row=row, column=col, padx=2, pady=2, sticky='nsew')
    return btn


def main():
    root = tk.Tk()
    root.title('Calculator')
    root.resizable(False, False)
    root.configure(bg='#f5f5f5')

    # ── wire dependencies ────────────────────────────────────
    display = DisplayManager(root)
    validator = Validator()
    engine = CalculatorEngine()
    history = HistoryManager()
    handler = InputHandler(display, validator, engine, history)

    # ── build button grid ────────────────────────────────────
    frame = tk.Frame(root, bg='#f5f5f5', padx=10, pady=10)
    frame.pack()

    for r, row in enumerate(LAYOUT):
        for c, label in enumerate(row):
            _make_button(
                frame, label, r, c,
                command=lambda l=label: handler.handle_button(l),
            )

    # ── keyboard bindings ────────────────────────────────────
    root.bind('<Key>', handler.handle_key)

    root.mainloop()


if __name__ == '__main__':
    main()
