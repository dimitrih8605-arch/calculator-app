"""History manager — persists and retrieves past calculations as JSON.

Stores each calculation as {expression, result, timestamp} in a JSON
array on disk. Handles file creation, reading, writing, and clearing.
"""

import json
import os
from datetime import datetime


class HistoryManager:
    """Manages the calculation history file."""

    def __init__(self, filepath: str = None):
        if filepath is None:
            filepath = os.path.join(
                os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
                'history.json',
            )
        self.filepath = filepath
        self._ensure_file()

    def _ensure_file(self):
        """Create an empty history file if none exists."""
        if not os.path.exists(self.filepath):
            with open(self.filepath, 'w') as f:
                json.dump([], f)

    def save(self, expression: str, result: str):
        """Append a calculation entry to the history."""
        entries = self.load()
        entries.append({
            'expression': expression,
            'result': result,
            'timestamp': datetime.now().isoformat(),
        })
        with open(self.filepath, 'w') as f:
            json.dump(entries, f, indent=2)

    def load(self) -> list:
        """Return all history entries."""
        try:
            with open(self.filepath, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def clear(self):
        """Remove all history entries."""
        with open(self.filepath, 'w') as f:
            json.dump([], f)
