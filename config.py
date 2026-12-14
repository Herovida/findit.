from pathlib import Path

import customtkinter as ctk

APP_DIR = Path(__file__).resolve().parent
DATA_DIR = APP_DIR / "data"
DATA_FILE = DATA_DIR / "items.json"
USERS_FILE = DATA_DIR / "users.json"
ASSETS_DIR = APP_DIR / "assets"
IMAGES_DIR = ASSETS_DIR / "images"
FONTS_DIR = ASSETS_DIR / "fonts"

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# Palet warna modern & lembut (selaras dengan logo FINDIT: teal & navy gelap)
BG_APP = "#F4F7FB"
BG_CARD = "#FFFFFF"
BG_SUBTLE = "#F8FAFC"
BORDER_SOFT = "#E2E8F0"
BORDER_INPUT = "#CBD5E1"

TEXT_PRIMARY = "#182848"
TEXT_SECONDARY = "#475569"
TEXT_MUTED = "#64748B"
TEXT_ON_PRIMARY = "#FFFFFF"

PRIMARY = "#0D9488"
PRIMARY_HOVER = "#0F766E"
PRIMARY_SOFT = "#E6F7F5"
PRIMARY_SOFT_HOVER = "#CCFBF1"
PRIMARY_TEXT = "#0F766E"

ADMIN_BG = "#EEF2FF"
ADMIN_HOVER = "#E0E7FF"
ADMIN_TEXT = "#4338CA"

USER_BG = "#ECFDF5"
USER_HOVER = "#A7F3D0"
USER_TEXT = "#047857"

LOST_BG = "#FEF3C7"
LOST_HOVER = "#FDE68A"
LOST_TEXT = "#B45309"
LOST_BOX_BG = "#FFFBEB"

FOUND_BG = "#D1FAE5"
FOUND_HOVER = "#A7F3D0"
FOUND_TEXT = "#047857"
FOUND_BOX_BG = "#ECFDF5"

DONE_BG = "#E0F2FE"
DONE_HOVER = "#BAE6FD"
DONE_TEXT = "#0369A1"

NEUTRAL_BG = "#F1F5F9"
NEUTRAL_HOVER = "#E2E8F0"

DANGER_BG = "#FEE2E2"
DANGER_HOVER = "#FECACA"
DANGER_TEXT = "#DC2626"

CATEGORIES = [
    ("Elektronik", "💻", "#DBEAFE", "#1D4ED8"),
    ("Dokumen/Kartu", "🪪", "#E0E7FF", "#4338CA"),
    ("Aksesori", "⌚", "#F3E8FF", "#7E22CE"),
    ("Pakaian", "👕", "#FFE4E6", "#BE123C"),
    ("Alat Tulis", "✏️", "#FEF3C7", "#B45309"),
    ("Kunci", "🔑", "#CCFBF1", "#0F766E"),
    ("Tas/Dompet", "🎒", "#FFEDD5", "#C2410C"),
    ("Lainnya", "📦", "#F1F5F9", "#475569"),
]
CATEGORY_NAMES = [c[0] for c in CATEGORIES]
CATEGORY_IMAGES = {
    "Elektronik": "elektronik",
    "Dokumen/Kartu": "dokumen",
    "Aksesori": "aksesoris",
    "Pakaian": "pakaian",
    "Alat Tulis": "alattulis",
    "Kunci": "kunci",
    "Tas/Dompet": "dompet",
    "Lainnya": "lainnya",
}
