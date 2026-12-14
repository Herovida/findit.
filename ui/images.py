"""Helper pemuatan aset gambar FINDIT dengan cache dan fallback aman."""

from functools import lru_cache

import customtkinter as ctk
from PIL import Image

from config import CATEGORY_IMAGES, IMAGES_DIR

STATUS_IMAGES = {
    "hilang": "hilang",
    "ditemukan": "ditemukan",
    "selesai": "selesai",
}

_IMAGE_REFS = []


def _normalize_size(size):
    if isinstance(size, (tuple, list)):
        return int(size[0]), int(size[1])
    val = int(size)
    return val, val


@lru_cache(maxsize=128)
def _load_cached_image(relative_path: str, width: int, height: int):
    path = IMAGES_DIR / relative_path
    if not path.is_file():
        return None
    try:
        with Image.open(path) as im:
            pil_img = im.convert("RGBA").copy()
        ctk_img = ctk.CTkImage(
            light_image=pil_img,
            dark_image=pil_img,
            size=(width, height),
        )
        _IMAGE_REFS.append(ctk_img)
        return ctk_img
    except Exception:
        return None


def load_image(relative_path, size):
    """Memuat gambar dari assets/images dengan ukuran (w, h) dan mengembalikan None jika gagal."""
    try:
        w, h = _normalize_size(size)
        return _load_cached_image(str(relative_path), w, h)
    except Exception:
        return None


def category_image(name, size=44):
    """Mengembalikan CTkImage ikon kategori, atau None jika tidak tersedia."""
    slug = CATEGORY_IMAGES.get(name)
    if not slug:
        return None
    return load_image(f"categories/{slug}.png", size)


def status_image(status_or_type, size=18):
    """Mengembalikan CTkImage ikon status (Hilang/Ditemukan/Selesai), atau None."""
    key = str(status_or_type or "").strip().lower()
    slug = STATUS_IMAGES.get(key)
    if not slug:
        return None
    return load_image(f"status/{slug}.png", size)


def logo_image(size=40):
    """Mengembalikan CTkImage logo aplikasi FINDIT, atau None jika tidak tersedia."""
    return load_image("logo.png", size)
