import customtkinter as ctk

from config import BG_CARD, BORDER_SOFT, PRIMARY_TEXT, TEXT_SECONDARY
from ui.components import page_header
from ui.fonts import font
from ui.images import logo_image


def show_about(app):
    app.set_active_nav("Tentang")
    app.clear_content()
    page_header(app, "Tentang FINDIT", "Informasi proyek aplikasi.")
    body = app.body_frame()

    card = ctk.CTkFrame(
        body,
        fg_color=BG_CARD,
        corner_radius=16,
        border_width=1,
        border_color=BORDER_SOFT,
    )
    card.pack(fill="x", padx=6, pady=6)

    logo = logo_image(120)
    if logo is not None:
        ctk.CTkLabel(card, text="", image=logo).pack(anchor="w", padx=24, pady=(24, 6))

    ctk.CTkLabel(
        card,
        text="FINDIT – Lost & Found Campus",
        font=font(20, "bold", heading=True),
        text_color=PRIMARY_TEXT,
    ).pack(anchor="w", padx=24, pady=(6, 10))

    text = (
        "FINDIT merupakan aplikasi desktop untuk membantu civitas kampus "
        "melaporkan dan mencari barang hilang maupun ditemukan.\n\n"
        "Teknologi:\n"
        "• Python & CustomTkinter untuk antarmuka GUI\n"
        "• JSON lokal (items.json & users.json) untuk penyimpanan data\n\n"
        "Fitur utama:\n"
        "• Login & Daftar akun pengguna (peran Admin & Mahasiswa)\n"
        "• Pencarian barang berdasarkan kategori\n"
        "• Pelaporan barang hilang/ditemukan dengan opsi Anonim\n"
        "• Pencocokan barang otomatis & riwayat selesai (Admin)\n\n"
        "Catatan: aplikasi ini merupakan prototipe lokal. Data tersimpan di "
        "komputer tempat aplikasi dijalankan."
    )
    ctk.CTkLabel(
        card,
        text=text,
        justify="left",
        anchor="w",
        text_color=TEXT_SECONDARY,
        font=font(14),
        wraplength=760,
    ).pack(fill="x", padx=24, pady=(0, 24))
