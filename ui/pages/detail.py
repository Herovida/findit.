from datetime import datetime
from tkinter import messagebox

import customtkinter as ctk

from config import (
    BG_APP,
    BG_CARD,
    BG_SUBTLE,
    BORDER_SOFT,
    NEUTRAL_BG,
    NEUTRAL_HOVER,
    PRIMARY_SOFT,
    PRIMARY_SOFT_HOVER,
    PRIMARY_TEXT,
    TEXT_MUTED,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
)
from services.storage import save_items
from ui.components import (
    _is_anonymous,
    _reporter_display,
    _reporter_role_label,
    _status_colors,
    _type_colors,
    category_badge,
    make_pill,
)
from ui.fonts import font
from ui.images import status_image


def mark_done(app, item):
    if not app._can_manage_item(item):
        return
    if not messagebox.askyesno(
        "Konfirmasi", f"Tandai laporan '{item['name']}' sebagai Selesai?"
    ):
        return
    app.refresh()
    for x in app.items:
        if x["id"] == item["id"]:
            x["status"] = "Selesai"
            x["updated_at"] = datetime.now().isoformat(timespec="seconds")
            break
    save_items(app.items)
    app._reload_current_page()


def delete_item(app, item):
    if not app._can_manage_item(item):
        messagebox.showwarning(
            "Akses Dibatasi",
            "Anda hanya dapat menghapus laporan milik Anda sendiri.",
        )
        return
    if not messagebox.askyesno("Konfirmasi", f"Hapus laporan '{item['name']}'?"):
        return
    app.refresh()
    app.items = [x for x in app.items if x["id"] != item["id"]]
    save_items(app.items)
    app._reload_current_page()


def show_detail(app, item):
    if app.detail_window is not None and app.detail_window.winfo_exists():
        app.detail_window.destroy()

    win = ctk.CTkToplevel(app)
    app.detail_window = win
    win.title(f"Detail Laporan — {item['name']}")
    win.geometry("560x580")
    win.minsize(490, 500)
    win.configure(fg_color=BG_APP)
    win.transient(app)
    win.grab_set()

    app.update_idletasks()
    x = app.winfo_x() + max((app.winfo_width() - 560) // 2, 0)
    y = app.winfo_y() + max((app.winfo_height() - 580) // 2, 0)
    win.geometry(f"560x580+{x}+{y}")

    card = ctk.CTkFrame(
        win,
        fg_color=BG_CARD,
        corner_radius=16,
        border_width=1,
        border_color=BORDER_SOFT,
    )
    card.pack(fill="both", expand=True, padx=18, pady=18)

    header_row = ctk.CTkFrame(card, fg_color="transparent")
    header_row.pack(fill="x", padx=20, pady=(18, 12))

    cat_thumb = category_badge(header_row, item.get("category", "Lainnya"), size=72)
    cat_thumb.pack(side="left", padx=(0, 14))

    header_right = ctk.CTkFrame(header_row, fg_color="transparent")
    header_right.pack(side="left", fill="both", expand=True)

    badges = ctk.CTkFrame(header_right, fg_color="transparent")
    badges.pack(fill="x", pady=(0, 6))
    type_bg, type_fg = _type_colors(item["type"])
    type_icon = status_image(item["type"], 16)
    make_pill(
        badges,
        f" {item['type'].upper()}" if type_icon else item["type"].upper(),
        type_bg,
        type_fg,
        icon=type_icon,
    ).pack(side="left")

    st_bg, st_fg = _status_colors(item["status"])
    st_icon = status_image(item["status"], 16)
    make_pill(
        badges,
        f" Status: {item['status']}" if st_icon else f"Status: {item['status']}",
        st_bg,
        st_fg,
        icon=st_icon,
    ).pack(side="left", padx=(8, 0))

    if _is_anonymous(item):
        make_pill(badges, "Anonim", NEUTRAL_BG, TEXT_MUTED).pack(
            side="left", padx=(8, 0)
        )

    ctk.CTkLabel(
        header_right,
        text=item["name"],
        font=font(21, "bold", heading=True),
        text_color=TEXT_PRIMARY,
        wraplength=390,
        justify="left",
    ).pack(anchor="w")

    info = ctk.CTkFrame(card, fg_color=BG_SUBTLE, corner_radius=12)
    info.pack(fill="x", padx=20, pady=(0, 12))
    info.grid_columnconfigure(1, weight=1)

    role_lbl = _reporter_role_label(item)
    reporter_disp = _reporter_display(item)
    rows = [
        ("ID Laporan", item["id"]),
        ("Kategori", item["category"]),
        ("Lokasi", item["location"]),
        ("Tanggal", item["date"]),
        (role_lbl, reporter_disp),
        ("Kontak", item["contact"]),
    ]
    for idx, (k, v) in enumerate(rows):
        ctk.CTkLabel(
            info,
            text=k,
            text_color=TEXT_MUTED,
            font=font(12, "bold"),
        ).grid(row=idx, column=0, sticky="w", padx=(14, 16), pady=6)
        ctk.CTkLabel(
            info,
            text=v,
            text_color=TEXT_PRIMARY,
            font=font(13),
            wraplength=330,
            justify="left",
        ).grid(row=idx, column=1, sticky="w", padx=(0, 14), pady=6)

    ctk.CTkLabel(
        card,
        text="Deskripsi",
        text_color=TEXT_MUTED,
        font=font(12, "bold"),
    ).pack(anchor="w", padx=20, pady=(4, 4))

    desc_box = ctk.CTkTextbox(
        card,
        height=95,
        font=font(13),
        corner_radius=10,
        fg_color=BG_SUBTLE,
        border_width=1,
        border_color=BORDER_SOFT,
        text_color=TEXT_PRIMARY,
    )
    desc_box.pack(fill="both", expand=True, padx=20, pady=(0, 14))
    desc_box.insert("1.0", item.get("description", "-"))
    desc_box.configure(state="disabled")

    btns = ctk.CTkFrame(card, fg_color="transparent")
    btns.pack(fill="x", padx=20, pady=(0, 18))

    if app._can_manage_item(item):
        def open_edit():
            win.destroy()
            app.show_form(item)

        ctk.CTkButton(
            btns,
            text="Edit Laporan",
            height=36,
            width=125,
            corner_radius=10,
            fg_color=PRIMARY_SOFT,
            hover_color=PRIMARY_SOFT_HOVER,
            text_color=PRIMARY_TEXT,
            font=font(13, "bold"),
            command=open_edit,
        ).pack(side="left")

    ctk.CTkButton(
        btns,
        text="Tutup",
        height=36,
        width=95,
        corner_radius=10,
        fg_color=NEUTRAL_BG,
        hover_color=NEUTRAL_HOVER,
        text_color=TEXT_SECONDARY,
        font=font(13),
        command=win.destroy,
    ).pack(side="right")
