"""Display manager — the calculator's visual screen area.

Two-line display:
  - Top line: previous expression + result history
  - Bottom line: current input being typed or result
Uses tkinter Labels on a clean, light-themed frame.
"""

import tkinter as tk


class DisplayManager:
    """Manages the calculator's read-only display area."""

    def __init__(self, parent):
        self.frame = tk.Frame(parent, bg='#f5f5f5', padx=14, pady=14)
        self.frame.pack(fill='x')

        # ponytail: two stringvars drive the labels — lighter than manual config()
        self.history_var = tk.StringVar(value='')
        self.display_var = tk.StringVar(value='0')

        self.history_label = tk.Label(
            self.frame, textvariable=self.history_var,
            anchor='e', font=('Segoe UI', 11),
            fg='#888888', bg='#f5f5f5', height=1,
        )
        self.history_label.pack(fill='x', pady=2)

        self.display_label = tk.Label(
            self.frame, textvariable=self.display_var,
            anchor='e', font=('Segoe UI', 28, 'bold'),
            fg='#222222', bg='#f5f5f5', height=1,
        )
        self.display_label.pack(fill='x')

    def update_expression(self, text: str):
        """Set the main display (current input or result)."""
        self.display_var.set(text if text else '0')

    def update_history(self, text: str):
        """Set the history line (previous expression)."""
        self.history_var.set(text)

    def clear(self):
        """Reset both display lines."""
        self.display_var.set('0')
        self.history_var.set('')
