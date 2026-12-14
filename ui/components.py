import customtkinter as ctk

from config import (
    BG_CARD,
    BORDER_SOFT,
    CATEGORIES,
    DANGER_BG,
    DANGER_HOVER,
    DANGER_TEXT,
    DONE_BG,
    DONE_HOVER,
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
from ui.fonts import font
from ui.images import category_image, status_image

_CATEGORY_META = {
    name: (emoji, bg, fg) for name, emoji, bg, fg in CATEGORIES
}


def _is_anonymous(item):
    reporter = str(item.get("reporter", "")).strip().lower()
    return bool(item.get("is_anonymous")) or reporter in ("", "anonim", "anonymous")


def _reporter_role_label(item):
    return "Penemu" if item.get("type") == "Ditemukan" else "Pelapor"


def _reporter_display(item):
    if _is_anonymous(item):
        return "Anonim"
    return item.get("reporter", "-")


def _type_colors(item_type):
    if item_type == "Hilang":
        return LOST_BG, LOST_TEXT
    return FOUND_BG, FOUND_TEXT


def _status_colors(status):
    if status == "Selesai":
        return DONE_BG, DONE_TEXT
    if status == "Hilang":
        return LOST_BG, LOST_TEXT
    return FOUND_BG, FOUND_TEXT


def category_badge(parent, category_name, size=40):
    """Menampilkan gambar kategori pada latar putih, atau badge emoji sebagai fallback."""
    img = category_image(category_name, size)
    if img is not None:
        lbl = ctk.CTkLabel(parent, text="", image=img, width=size, height=size)
        return lbl

    emoji, badge_bg, badge_fg = _CATEGORY_META.get(
        category_name, ("📦", NEUTRAL_BG, TEXT_SECONDARY)
    )
    badge = ctk.CTkFrame(
        parent,
        fg_color=badge_bg,
        corner_radius=10,
        width=size,
        height=size,
    )
    badge.pack_propagate(False)
    emoji_lbl = ctk.CTkLabel(
        badge,
        text=emoji,
        font=font(max(int(size * 0.46), 14)),
        text_color=badge_fg,
    )
    emoji_lbl.place(relx=0.5, rely=0.5, anchor="center")
    return badge


def make_pill(parent, text, fg_color, text_color, icon=None):
    pill = ctk.CTkFrame(parent, fg_color=fg_color, corner_radius=8)
    lbl = ctk.CTkLabel(
        pill,
        text=text,
        text_color=text_color,
        font=font(11, "bold"),
    )
    if icon is not None:
        lbl.configure(image=icon, compound="left")
    lbl.pack(padx=10, pady=3)
    return pill


def page_header(app, title, subtitle=""):
    header = ctk.CTkFrame(app.content, fg_color="transparent")
    header.grid(row=0, column=0, sticky="ew", padx=30, pady=(26, 10))
    ctk.CTkLabel(
        header,
        text=title,
        font=font(26, "bold", heading=True),
        text_color=TEXT_PRIMARY,
    ).pack(anchor="w")
    if subtitle:
        ctk.CTkLabel(
            header,
            text=subtitle,
            font=font(13),
            text_color=TEXT_MUTED,
        ).pack(anchor="w", pady=(4, 0))


def empty_state(parent, text, icon_status=None):
    box = ctk.CTkFrame(
        parent,
        fg_color=BG_CARD,
        corner_radius=14,
        border_width=1,
        border_color=BORDER_SOFT,
    )
    box.pack(fill="x", padx=6, pady=8)

    if icon_status:
        st_img = status_image(icon_status, 48)
        if st_img is not None:
            ctk.CTkLabel(box, text="", image=st_img).pack(pady=(20, 6))
            ctk.CTkLabel(
                box,
                text=text,
                text_color=TEXT_MUTED,
                font=font(13),
            ).pack(padx=20, pady=(0, 22))
            return

    ctk.CTkLabel(
        box,
        text=text,
        text_color=TEXT_MUTED,
        font=font(13),
    ).pack(padx=20, pady=24)


def item_card(app, parent, item, show_actions=False):
    card = ctk.CTkFrame(
        parent,
        fg_color=BG_CARD,
        corner_radius=16,
        border_width=1,
        border_color=BORDER_SOFT,
    )
    card.pack(fill="x", pady=6, padx=6)

    top = ctk.CTkFrame(card, fg_color="transparent")
    top.pack(fill="x", padx=18, pady=(14, 8))

    type_bg, type_fg = _type_colors(item["type"])
    type_icon = status_image(item["type"], 16)
    make_pill(
        top,
        f" {item['type'].upper()}" if type_icon else item["type"].upper(),
        type_bg,
        type_fg,
        icon=type_icon,
    ).pack(side="left")

    if _is_anonymous(item):
        make_pill(top, "ANONIM", NEUTRAL_BG, TEXT_MUTED).pack(
            side="left", padx=(6, 0)
        )

    if (
        not app.is_admin()
        and app.current_user
        and item.get("created_by") == app.current_user.get("username")
    ):
        make_pill(top, "MILIK SAYA", PRIMARY_SOFT, PRIMARY_TEXT).pack(
            side="left", padx=(6, 0)
        )

    st_bg, st_fg = _status_colors(item["status"])
    st_icon = status_image(item["status"], 16)
    make_pill(
        top,
        f" Status: {item['status']}" if st_icon else f"Status: {item['status']}",
        st_bg,
        st_fg,
        icon=st_icon,
    ).pack(side="right")

    info_row = ctk.CTkFrame(card, fg_color="transparent")
    info_row.pack(fill="x", padx=18, pady=(0, 12))

    thumb = category_badge(info_row, item.get("category", "Lainnya"), size=40)
    thumb.pack(side="left", padx=(0, 12))

    text_col = ctk.CTkFrame(info_row, fg_color="transparent")
    text_col.pack(side="left", fill="x", expand=True)

    ctk.CTkLabel(
        text_col,
        text=item["name"],
        text_color=TEXT_PRIMARY,
        font=font(17, "bold", heading=True),
    ).pack(anchor="w")

    role_lbl = _reporter_role_label(item)
    reporter_disp = _reporter_display(item)
    meta_text = (
        f"{item['category']}  •  {item['location']}  •  {item['date']}  •  "
        f"{role_lbl}: {reporter_disp}"
    )
    ctk.CTkLabel(
        text_col,
        text=meta_text,
        text_color=TEXT_MUTED,
        font=font(12),
    ).pack(anchor="w", pady=(2, 0))

    if show_actions:
        actions = ctk.CTkFrame(card, fg_color="transparent")
        actions.pack(fill="x", padx=14, pady=(0, 14))
        ctk.CTkButton(
            actions,
            text="Detail",
            width=82,
            height=31,
            corner_radius=10,
            fg_color=PRIMARY_SOFT,
            hover_color=PRIMARY_SOFT_HOVER,
            text_color=PRIMARY_TEXT,
            font=font(12, "bold"),
            command=lambda x=item: app.show_detail(x),
        ).pack(side="left", padx=4)

        if app._can_manage_item(item):
            ctk.CTkButton(
                actions,
                text="Edit",
                width=74,
                height=31,
                corner_radius=10,
                fg_color=NEUTRAL_BG,
                hover_color=NEUTRAL_HOVER,
                text_color=TEXT_SECONDARY,
                font=font(12, "bold"),
                command=lambda x=item: app.show_form(x),
            ).pack(side="left", padx=4)

            if item.get("status") != "Selesai":
                ctk.CTkButton(
                    actions,
                    text="Tandai Selesai",
                    width=115,
                    height=31,
                    corner_radius=10,
                    fg_color=DONE_BG,
                    hover_color=DONE_HOVER,
                    text_color=DONE_TEXT,
                    font=font(12, "bold"),
                    command=lambda x=item: app.mark_done(x),
                ).pack(side="left", padx=4)

            ctk.CTkButton(
                actions,
                text="Hapus",
                width=76,
                height=31,
                corner_radius=10,
                fg_color=DANGER_BG,
                hover_color=DANGER_HOVER,
                text_color=DANGER_TEXT,
                font=font(12, "bold"),
                command=lambda x=item: app.delete_item(x),
            ).pack(side="left", padx=4)
