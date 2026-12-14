from datetime import datetime
from tkinter import messagebox

import customtkinter as ctk

from config import (
    BG_CARD,
    BORDER_SOFT,
    DONE_BG,
    DONE_HOVER,
    DONE_TEXT,
    FOUND_BG,
    FOUND_BOX_BG,
    FOUND_HOVER,
    FOUND_TEXT,
    LOST_BG,
    LOST_BOX_BG,
    LOST_HOVER,
    LOST_TEXT,
    PRIMARY_SOFT,
    PRIMARY_TEXT,
    TEXT_MUTED,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
)
from services.matching import find_matches
from services.storage import save_items
from ui.components import _reporter_display, empty_state, make_pill, page_header
from ui.fonts import font
from ui.images import status_image


def show_matches(app):
    app.refresh()
    app.set_active_nav("Pencocokan")
    app.clear_content()
    page_header(
        app,
        "Pencocokan Barang",
        "Rekomendasi pasangan laporan berdasarkan kategori, kemiripan nama, dan lokasi.",
    )
    body = app.body_frame()

    matches = find_matches(app.items)
    if not matches:
        empty_state(
            body,
            "Belum ada pasangan laporan yang cukup sesuai.",
            icon_status="Hilang",
        )

    def resolve_pair(lost_item, found_item):
        if not messagebox.askyesno(
            "Verifikasi Kecocokan",
            f"Tandai '{lost_item['name']}' dan '{found_item['name']}' sebagai Selesai?",
        ):
            return
        app.refresh()
        now = datetime.now().isoformat(timespec="seconds")
        for x in app.items:
            if x["id"] in (lost_item["id"], found_item["id"]):
                x["status"] = "Selesai"
                x["updated_at"] = now
        save_items(app.items)
        app.show_matches()

    lost_icon = status_image("Hilang", 18)
    found_icon = status_image("Ditemukan", 18)
    done_icon = status_image("Selesai", 18)

    for score, a, b in matches:
        card = ctk.CTkFrame(
            body,
            fg_color=BG_CARD,
            corner_radius=16,
            border_width=1,
            border_color=BORDER_SOFT,
        )
        card.pack(fill="x", padx=6, pady=7)

        top = ctk.CTkFrame(card, fg_color="transparent")
        top.pack(fill="x", padx=18, pady=(14, 10))
        make_pill(
            top, f"Potensi Kecocokan: {score}/5", PRIMARY_SOFT, PRIMARY_TEXT
        ).pack(side="left")

        pair = ctk.CTkFrame(card, fg_color="transparent")
        pair.pack(fill="x", padx=18)
        pair.grid_columnconfigure((0, 1), weight=1)

        lost_box = ctk.CTkFrame(pair, fg_color=LOST_BOX_BG, corner_radius=12)
        lost_box.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        lost_hdr = ctk.CTkLabel(
            lost_box,
            text=" BARANG HILANG" if lost_icon else "BARANG HILANG",
            text_color=LOST_TEXT,
            font=font(11, "bold"),
        )
        if lost_icon is not None:
            lost_hdr.configure(image=lost_icon, compound="left")
        lost_hdr.pack(anchor="w", padx=14, pady=(10, 2))

        ctk.CTkLabel(
            lost_box,
            text=a["name"],
            text_color=TEXT_PRIMARY,
            font=font(15, "bold", heading=True),
        ).pack(anchor="w", padx=14)
        ctk.CTkLabel(
            lost_box,
            text=f"{a['location']}  •  Pelapor: {_reporter_display(a)}",
            text_color=TEXT_SECONDARY,
            font=font(12),
        ).pack(anchor="w", padx=14, pady=(2, 12))

        found_box = ctk.CTkFrame(pair, fg_color=FOUND_BOX_BG, corner_radius=12)
        found_box.grid(row=0, column=1, sticky="nsew", padx=(6, 0))
        found_hdr = ctk.CTkLabel(
            found_box,
            text=" BARANG DITEMUKAN" if found_icon else "BARANG DITEMUKAN",
            text_color=FOUND_TEXT,
            font=font(11, "bold"),
        )
        if found_icon is not None:
            found_hdr.configure(image=found_icon, compound="left")
        found_hdr.pack(anchor="w", padx=14, pady=(10, 2))

        ctk.CTkLabel(
            found_box,
            text=b["name"],
            text_color=TEXT_PRIMARY,
            font=font(15, "bold", heading=True),
        ).pack(anchor="w", padx=14)
        ctk.CTkLabel(
            found_box,
            text=f"{b['location']}  •  Penemu: {_reporter_display(b)}",
            text_color=TEXT_SECONDARY,
            font=font(12),
        ).pack(anchor="w", padx=14, pady=(2, 12))

        ctk.CTkLabel(
            card,
            text="Periksa detail dan verifikasi kepemilikan sebelum proses pengembalian.",
            text_color=TEXT_MUTED,
            font=font(12),
            wraplength=700,
        ).pack(anchor="w", padx=18, pady=(10, 8))

        actions = ctk.CTkFrame(card, fg_color="transparent")
        actions.pack(fill="x", padx=14, pady=(0, 14))
        ctk.CTkButton(
            actions,
            text="Detail Hilang",
            width=120,
            height=31,
            corner_radius=10,
            fg_color=LOST_BG,
            hover_color=LOST_HOVER,
            text_color=LOST_TEXT,
            font=font(12, "bold"),
            command=lambda x=a: app.show_detail(x),
        ).pack(side="left", padx=4)
        ctk.CTkButton(
            actions,
            text="Detail Ditemukan",
            width=135,
            height=31,
            corner_radius=10,
            fg_color=FOUND_BG,
            hover_color=FOUND_HOVER,
            text_color=FOUND_TEXT,
            font=font(12, "bold"),
            command=lambda x=b: app.show_detail(x),
        ).pack(side="left", padx=4)

        resolve_btn = ctk.CTkButton(
            actions,
            text="Cocok & Selesaikan",
            width=165,
            height=31,
            corner_radius=10,
            fg_color=DONE_BG,
            hover_color=DONE_HOVER,
            text_color=DONE_TEXT,
            font=font(12, "bold"),
            command=lambda la=a, fb=b: resolve_pair(la, fb),
        )
        if done_icon is not None:
            resolve_btn.configure(image=done_icon, compound="left")
        resolve_btn.pack(side="right", padx=4)
