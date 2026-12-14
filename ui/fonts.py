"""Helper pemuatan font khusus FINDIT (Montserrat & Inter) dengan fallback aman."""

import sys

import customtkinter as ctk

from config import FONTS_DIR

FONT_FILES = {
    "Montserrat": [
        "Montserrat-Bold.ttf",
        "Montserrat-SemiBold.ttf",
    ],
    "Inter": [
        "Inter-Regular.ttf",
        "Inter-Medium.ttf",
        "Inter-SemiBold.ttf",
    ],
}

_LOADED_FAMILIES = set()
_LOADED_FILES = []


def load_fonts():
    """Memuat file TTF dari assets/fonts tanpa crash jika folder/file tidak tersedia."""
    _LOADED_FAMILIES.clear()
    _LOADED_FILES.clear()

    if not FONTS_DIR.is_dir():
        return list(_LOADED_FILES)

    for family, filenames in FONT_FILES.items():
        for filename in filenames:
            path = FONTS_DIR / filename
            if not path.is_file():
                continue
            try:
                if ctk.FontManager.load_font(str(path)):
                    _LOADED_FAMILIES.add(family)
                    _LOADED_FILES.append(filename)
            except Exception:
                pass

    return list(_LOADED_FILES)


def get_loaded_fonts():
    return list(_LOADED_FILES)


def _fallback_family():
    if sys.platform.startswith("win"):
        return "Segoe UI"
    return None


def font(size, weight="normal", heading=False):
    """Mengembalikan CTkFont dengan Montserrat (heading) atau Inter (isi), atau fallback sistem."""
    family = None
    if heading and "Montserrat" in _LOADED_FAMILIES:
        family = "Montserrat"
    elif not heading and "Inter" in _LOADED_FAMILIES:
        family = "Inter"
    elif "Montserrat" in _LOADED_FAMILIES:
        family = "Montserrat"
    elif "Inter" in _LOADED_FAMILIES:
        family = "Inter"
    else:
        family = _fallback_family()

    # Tkinter CTkFont hanya menerima 'normal' atau 'bold'
    norm_weight = "bold" if str(weight).lower() in ("bold", "semibold") else "normal"
    if family:
        return ctk.CTkFont(family=family, size=size, weight=norm_weight)
    return ctk.CTkFont(size=size, weight=norm_weight)
