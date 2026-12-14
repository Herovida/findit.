import customtkinter as ctk

from config import (
    BG_CARD,
    BORDER_SOFT,
    FOUND_BG,
    FOUND_TEXT,
    LOST_BG,
    LOST_TEXT,
    PRIMARY,
    PRIMARY_HOVER,
    TEXT_MUTED,
    TEXT_PRIMARY,
    USER_BG,
    USER_HOVER,
    USER_TEXT,
)
from ui.components import empty_state, item_card, make_pill, page_header
from ui.fonts import font
from ui.images import logo_image


def show_user_home(app):
    app.refresh()
    app.set_active_nav("Beranda")
    app.clear_content()
    user_name = (
        app.current_user.get("name", "Mahasiswa") if app.current_user else "Mahasiswa"
    )
    page_header(
        app,
        f"Halo, {user_name}",
        "Laporkan barang hilang atau temuan dengan mudah, dan cari berdasarkan kategori.",
    )
    body = app.body_frame()

    # Dua kartu aksi utama untuk pengguna
    hero = ctk.CTkFrame(body, fg_color="transparent")
    hero.pack(fill="x", pady=(4, 10))
    hero.grid_columnconfigure((0, 1), weight=1)

    report_card = ctk.CTkFrame(
        hero,
        fg_color=BG_CARD,
        corner_radius=16,
        border_width=1,
        border_color=BORDER_SOFT,
    )
    report_card.grid(row=0, column=0, sticky="nsew", padx=(6, 6))

    report_top = ctk.CTkFrame(report_card, fg_color="transparent")
    report_top.pack(fill="x", padx=18, pady=(16, 8))
    make_pill(
        report_top, "LAPORKAN BARANG", LOST_BG, LOST_TEXT
    ).pack(side="left")
    small_logo = logo_image(36)
    if small_logo is not None:
        ctk.CTkLabel(report_top, text="", image=small_logo).pack(side="right")

    ctk.CTkLabel(
        report_card,
        text="Kehilangan atau menemukan sesuatu?",
        font=font(16, "bold", heading=True),
        text_color=TEXT_PRIMARY,
    ).pack(anchor="w", padx=18)
    ctk.CTkLabel(
        report_card,
        text="Buat laporan baru dengan cepat. Anda juga bisa memilih tampil sebagai Anonim.",
        font=font(12),
        text_color=TEXT_MUTED,
        wraplength=360,
        justify="left",
    ).pack(anchor="w", padx=18, pady=(4, 14))
    ctk.CTkButton(
        report_card,
        text="＋  Buat Laporan Sekarang",
        height=38,
        corner_radius=10,
        fg_color=PRIMARY,
        hover_color=PRIMARY_HOVER,
        font=font(13, "bold"),
        command=app.show_form,
    ).pack(anchor="w", padx=18, pady=(0, 18))

    browse_card = ctk.CTkFrame(
        hero,
        fg_color=BG_CARD,
        corner_radius=16,
        border_width=1,
        border_color=BORDER_SOFT,
    )
    browse_card.grid(row=0, column=1, sticky="nsew", padx=(6, 6))
    make_pill(
        browse_card, "TELUSURI KATEGORI", FOUND_BG, FOUND_TEXT
    ).pack(anchor="w", padx=18, pady=(16, 8))
    ctk.CTkLabel(
        browse_card,
        text="Cari barang berdasarkan kategori",
        font=font(16, "bold", heading=True),
        text_color=TEXT_PRIMARY,
    ).pack(anchor="w", padx=18)
    ctk.CTkLabel(
        browse_card,
        text="Pilih kategori seperti Elektronik, Dokumen, Kunci, atau Tas/Dompet untuk mempersempit pencarian.",
        font=font(12),
        text_color=TEXT_MUTED,
        wraplength=360,
        justify="left",
    ).pack(anchor="w", padx=18, pady=(4, 14))
    ctk.CTkButton(
        browse_card,
        text="⊞  Buka Pencarian Kategori",
        height=38,
        corner_radius=10,
        fg_color=USER_BG,
        hover_color=USER_HOVER,
        text_color=USER_TEXT,
        font=font(13, "bold"),
        command=app.show_categories,
    ).pack(anchor="w", padx=18, pady=(0, 18))

    # Ringkasan singkat aktif kampus
    active_items = [x for x in app.items if x["status"] != "Selesai"]
    ctk.CTkLabel(
        body,
        text=f"Laporan Aktif di Kampus ({len(active_items)})",
        font=font(18, "bold", heading=True),
        text_color=TEXT_PRIMARY,
    ).pack(anchor="w", padx=6, pady=(14, 8))

    recent_active = sorted(
        active_items, key=lambda x: x.get("created_at", ""), reverse=True
    )[:5]
    if not recent_active:
        empty_state(body, "Belum ada laporan aktif saat ini.")
    else:
        for item in recent_active:
            item_card(app, body, item, show_actions=True)
