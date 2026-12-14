import json
from tkinter import messagebox

from config import DATA_DIR, DATA_FILE


def ensure_data_file():
    DATA_DIR.mkdir(exist_ok=True)
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]", encoding="utf-8")


def load_items():
    ensure_data_file()
    try:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        messagebox.showerror("Kesalahan Data", "File items.json tidak dapat dibaca.")
        return []


def save_items(items):
    ensure_data_file()
    DATA_FILE.write_text(
        json.dumps(items, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )
