import os
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO)

list_of_files = [
    "src/__init__.py",
    "src/helper.py",
    ".env",
    "setup.py",
    "app.py",
    "research/trials.pynb"
]

for filepath in list_of_files:
    file_path = Path(filepath)
    if not file_path.exists():
        logging.info(f"Creating file: {filepath}")
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.touch()
    else:
        logging.info(f"File already exists: {filepath}")