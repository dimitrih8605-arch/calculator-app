# Simple Calculator

A lightweight, tkinter-based calculator with proper arithmetic operator
precedence (×÷ before +−), keyboard support, and calculation history.

## Features

- **Basic arithmetic**: addition, subtraction, multiplication, division
- **Decimal & negative numbers**
- **Operator precedence**: multiplication/division evaluated before addition/subtraction
- **Keyboard input**: type numbers and operators directly
- **History**: previous calculations saved as JSON
- **Error handling**: divide-by-zero, overflow, and invalid expressions
- **No eval()**: safe Shunting Yard → RPN pipeline

## Quick Start

```bash
python main.py
```

## Usage

| Button | Action              | Keyboard      |
|--------|---------------------|---------------|
| 0–9    | Enter digit         | 0–9           |
| .      | Decimal point       | .             |
| + − × ÷| Operator            | + − * /       |
| =      | Calculate result    | Enter         |
| C      | Clear all           | Escape        |
| DEL    | Delete last char    | Backspace     |
| %      | Divide by 100       | %             |

## Architecture

```
Display → InputHandler → Validator → Parser → Engine → History
                                    ↕
                              Shunting Yard
                               (infix→RPN)
```

- **Display** — tkinter Labels for current input and previous result
- **Input/Controller** — routes button presses and keyboard events
- **Validator** — checks expression validity (consecutive operators, decimals, etc.)
- **Parser** — tokenizes and converts infix to Reverse Polish Notation
- **Engine** — evaluates RPN on a stack machine
- **History** — persists calculations as `history.json`

## Project Structure

```
calculator-app/
├── main.py              # Application entry point
├── src/
│   ├── display/         # DisplayManager (UI screen)
│   ├── input/           # InputHandler (controller)
│   ├── parser/          # ExpressionParser (Shunting Yard)
│   ├── engine/          # CalculatorEngine (RPN evaluation)
│   ├── validation/      # Validator (business rules)
│   └── history/         # HistoryManager (JSON persistence)
├── tests/
│   ├── test_validation.py
│   ├── test_parser.py
│   └── test_engine.py
└── README.md
```

## Running Tests

```bash
python tests/test_validation.py
python tests/test_parser.py
python tests/test_engine.py
```

## Developer Notes

### Expression Pipeline

1. User types an expression via buttons or keyboard
2. On `=`, the expression string is sent to the Validator
3. If valid, the Parser tokenizes the string and converts tokens to RPN
4. The Engine evaluates the RPN on a numeric stack
5. Result is displayed and saved to history

### Error Messages

| Condition           | Display              |
|---------------------|----------------------|
| Invalid expression  | `Invalid Expression` |
| Division by zero    | `Cannot divide by zero` |
| Number too large    | `Number Too Large`   |
| Unknown error       | `Calculation Error`  |

### No eval()

The calculator **never** uses Python's built-in `eval()`. Infix
expressions are parsed via the Shunting Yard algorithm and evaluated
on a stack machine, making the calculator safe from code injection.
