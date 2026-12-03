"""Настройка пути к основному проекту expense-tracker-lab2 для pytest."""

import os
import sys
from pathlib import Path

DEFAULT_APP_DIR = Path(__file__).resolve().parent.parent / "expense-tracker-lab2"
APP_DIR = Path(os.environ.get("EXPENSE_TRACKER_PATH", DEFAULT_APP_DIR)).resolve()

if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))
