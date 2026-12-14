import customtkinter as ctk

from config import (
    ADMIN_BG,
    ADMIN_HOVER,
    ADMIN_TEXT,
    BG_CARD,
    BORDER_SOFT,
    DONE_BG,
    DONE_TEXT,
    FOUND_BG,
    FOUND_TEXT,
    LOST_BG,
    LOST_TEXT,
    NEUTRAL_BG,
    NEUTRAL_HOVER,
    PRIMARY_SOFT,
    PRIMARY_SOFT_HOVER,
    PRIMARY_TEXT,
    TEXT_MUTED,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
)
from ui.components import empty_state, item_card, page_header
from ui.fonts import font
from ui.images import logo_image, status_image


def show_dashboard(app):
    app.refresh()
    app.set_active_nav("Dashboard")
    app.clear_content()
    page_header(
        app,
        "Dashboard Admin",
        "Pantau statistik laporan kampus, verifikasi kecocokan, dan kelola status barang.",
    )
    body = app.body_frame()

    total = len(app.items)
    lost = sum(
        1 for x in app.items if x["type"] == "Hilang" and x["status"] != "Selesai"
    )
    found = sum(
        1
        for x in app.items
        if x["type"] == "Ditemukan" and x["status"] != "Selesai"
    )
    done = sum(1 for x in app.items if x["status"] == "Selesai")

    stats = ctk.CTkFrame(body, fg_color="transparent")
    stats.pack(fill="x", pady=(6, 10))

    stat_cards = [
        ("Total Laporan", total, PRIMARY_TEXT, PRIMARY_SOFT, logo_image(44)),
        ("Barang Hilang", lost, LOST_TEXT, LOST_BG, status_image("Hilang", 44)),
        ("Barang Ditemukan", found, FOUND_TEXT, FOUND_BG, status_image("Ditemukan", 44)),
        ("Selesai", done, DONE_TEXT, DONE_BG, status_image("Selesai", 44)),
    ]

    for label, value, color, badge_bg, stat_icon in stat_cards:
        card = ctk.CTkFrame(
            stats,
            corner_radius=16,
            fg_color=BG_CARD,
            border_width=1,
            border_color=BORDER_SOFT,
        )
        card.pack(side="left", expand=True, fill="both", padx=6)

        accent = ctk.CTkFrame(card, height=4, corner_radius=4, fg_color=badge_bg)
        accent.pack(fill="x", padx=16, pady=(14, 10))

        card_body = ctk.CTkFrame(card, fg_color="transparent")
        card_body.pack(fill="x", padx=16, pady=(0, 16))

        left_col = ctk.CTkFrame(card_body, fg_color="transparent")
        left_col.pack(side="left", fill="x", expand=True)

        ctk.CTkLabel(
            left_col,
            text=label,
            text_color=TEXT_MUTED,
            font=font(12, "bold"),
        ).pack(anchor="w")
        ctk.CTkLabel(
            left_col,
            text=str(value),
            text_color=color,
            font=font(30, "bold", heading=True),
        ).pack(anchor="w", pady=(4, 0))

        if stat_icon is not None:
            ctk.CTkLabel(card_body, text="", image=stat_icon).pack(
                side="right", padx=(8, 0)
            )

    # Aksi cepat admin
    quick = ctk.CTkFrame(
        body,
        fg_color=BG_CARD,
        corner_radius=16,
        border_width=1,
        border_color=BORDER_SOFT,
    )
    quick.pack(fill="x", padx=6, pady=8)
    ctk.CTkLabel(
        quick,
        text="Aksi Pengelola Kampus",
        font=font(14, "bold", heading=True),
        text_color=TEXT_PRIMARY,
    ).pack(anchor="w", padx=18, pady=(14, 8))

    q_btns = ctk.CTkFrame(quick, fg_color="transparent")
    q_btns.pack(fill="x", padx=14, pady=(0, 14))
    for text, bg, hover, fg, cmd in [
        (
            "Kelola Semua Laporan",
            PRIMARY_SOFT,
            PRIMARY_SOFT_HOVER,
            PRIMARY_TEXT,
            app.show_items,
        ),
        (
            "Periksa Pencocokan",
            ADMIN_BG,
            ADMIN_HOVER,
            ADMIN_TEXT,
            app.show_matches,
        ),
        (
            "Jelajahi Kategori",
            NEUTRAL_BG,
            NEUTRAL_HOVER,
            TEXT_SECONDARY,
            app.show_categories,
        ),
    ]:
        ctk.CTkButton(
            q_btns,
            text=text,
            height=34,
            corner_radius=10,
            fg_color=bg,
            hover_color=hover,
            text_color=fg,
            font=font(12, "bold"),
            command=cmd,
        ).pack(side="left", padx=4)

    ctk.CTkLabel(
        body,
        text="Laporan Terbaru",
        font=font(18, "bold", heading=True),
        text_color=TEXT_PRIMARY,
    ).pack(anchor="w", padx=6, pady=(14, 8))

    recent = sorted(
        app.items, key=lambda x: x.get("created_at", ""), reverse=True
    )[:5]
    if not recent:
        empty_state(
            body, "Belum ada laporan. Mulai dengan membuat laporan pertama."
        )
    else:
        for item in recent:
            item_card(app, body, item, show_actions=True)
