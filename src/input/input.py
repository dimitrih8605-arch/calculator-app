"""Input handler — processes button presses and keyboard events.

Acts as the controller in the calculator architecture. Receives raw
button/keyboard events, validates input context, coordinates with
the display, validator, engine, and history modules.
"""

from src.engine.engine import CalculationError


class InputHandler:
    """Processes user input and orchestrates the calculator flow."""

    OPMAP = {'*': '×', '/': '÷'}  # keyboard → display mapping

    def __init__(self, display, validator, engine, history):
        self.display = display
        self.validator = validator
        self.engine = engine
        self.history = history
        self.expression = ''
        self.just_calculated = False

    # ── public API ──────────────────────────────────────────────

    def handle_button(self, button: str):
        """Route a button-press event."""
        dispatch = {
            'C': self._clear,
            'DEL': self._delete,
            '=': self._calculate,
            '%': self._percent,
            '.': self._decimal,
        }
        handler = dispatch.get(button)
        if handler:
            handler()
        elif button in '0123456789':
            self._digit(button)
        elif button in '+-×÷*/':
            self._operator(button)

    def handle_key(self, event):
        """Handle a keyboard key-press event."""
        key = event.char
        if key.isdigit():
            self.handle_button(key)
        elif key == '.':
            self.handle_button('.')
        elif key == '+':
            self.handle_button('+')
        elif key == '-':
            self.handle_button('-')
        elif key == '*':
            self.handle_button('*')
        elif key == '/':
            self.handle_button('/')
        elif key == '%':
            self.handle_button('%')
        elif key == '=' or event.keysym == 'Return':
            self.handle_button('=')
        elif event.keysym == 'BackSpace':
            self.handle_button('DEL')
        elif event.keysym == 'Escape':
            self.handle_button('C')

    # ── internal helpers ────────────────────────────────────────

    def _digit(self, d: str):
        if self.just_calculated:
            self.expression = ''
            self.just_calculated = False
        self.expression += d
        self.display.update_expression(self.expression)

    def _decimal(self):
        if self.just_calculated:
            self.expression = '0'
            self.just_calculated = False
        last_num = self._current_number()
        if '.' not in last_num:
            self.expression += '.'
            self.display.update_expression(self.expression)

    def _operator(self, op: str):
        op = self.OPMAP.get(op, op)
        self.just_calculated = False

        if self.expression and self.expression[-1] in '+-×÷':
            if op == '-':
                # unary minus after another operator
                if self.expression[-1] != '-':
                    self.expression += op
            else:
                # replace trailing operator
                self.expression = self.expression[:-1] + op
        else:
            self.expression += op

        self.display.update_expression(self.expression)

    def _percent(self):
        """Divide the current number by 100 in-place."""
        if not self.expression:
            return
        num = self._current_number()
        if not num:
            return
        try:
            val = float(num)
        except ValueError:
            return
        val /= 100.0
        formatted = (
            str(int(val))
            if val == int(val) and abs(val) < 1e15
            else f'{val:g}'
        )
        self.expression = self.expression[: -len(num)] + formatted
        self.display.update_expression(self.expression)

    def _delete(self):
        if self.just_calculated:
            self._clear()
            return
        if self.expression:
            self.expression = self.expression[:-1]
        self.display.update_expression(self.expression if self.expression else '0')

    def _clear(self):
        self.expression = ''
        self.just_calculated = False
        self.display.update_expression('0')
        self.display.update_history('')

    def _calculate(self):
        if not self.expression:
            return

        # Validate
        is_valid, error = self.validator.validate_expression(self.expression)
        if not is_valid:
            self.display.update_expression(error)
            self.just_calculated = True
            self.expression = ''  # reset on error
            return

        # Evaluate
        try:
            result = self.engine.evaluate(self.expression)
        except CalculationError as e:
            self.display.update_expression(str(e))
            self.just_calculated = True
            self.expression = ''
            return

        # Success
        self.display.update_history(f'{self.expression} = {result}')
        self.display.update_expression(result)
        self.history.save(self.expression, result)
        self.expression = result
        self.just_calculated = True

    def _current_number(self) -> str:
        """Return the number being typed (after the last operator)."""
        for i in range(len(self.expression) - 1, -1, -1):
            if self.expression[i] in '+-×÷':
                return self.expression[i + 1:]
        return self.expression
