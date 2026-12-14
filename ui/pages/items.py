import customtkinter as ctk

from config import (
    BG_CARD,
    BG_SUBTLE,
    BORDER_INPUT,
    BORDER_SOFT,
    CATEGORY_NAMES,
)
from ui.components import empty_state, item_card, page_header
from ui.fonts import font


def show_items(app):
    app.refresh()
    app.set_active_nav("Kelola Laporan" if app.is_admin() else "Daftar Barang")
    app.clear_content()
    subtitle = (
        "Kelola seluruh laporan masuk, ubah status, atau hapus data."
        if app.is_admin()
        else "Cari dan filter barang hilang maupun ditemukan di kampus."
    )
    page_header(
        app,
        "Kelola Laporan" if app.is_admin() else "Daftar Barang",
        subtitle,
    )
    body = app.body_frame()

    controls = ctk.CTkFrame(
        body,
        fg_color=BG_CARD,
        corner_radius=14,
        border_width=1,
        border_color=BORDER_SOFT,
    )
    controls.pack(fill="x", padx=6, pady=6)

    search = ctk.CTkEntry(
        controls,
        placeholder_text="Cari nama, lokasi, kategori, atau pelapor...",
        height=38,
        font=font(13),
        corner_radius=10,
        border_width=1,
        border_color=BORDER_INPUT,
        fg_color=BG_SUBTLE,
    )
    search.pack(side="left", fill="x", expand=True, padx=12, pady=12)

    type_filter = ctk.CTkComboBox(
        controls,
        values=["Semua", "Hilang", "Ditemukan"],
        width=130,
        height=36,
        font=font(12),
        corner_radius=10,
        border_width=1,
        border_color=BORDER_INPUT,
        fg_color=BG_SUBTLE,
        state="readonly",
    )
    type_filter.set("Semua")
    type_filter.pack(side="left", padx=4)

    category_filter = ctk.CTkComboBox(
        controls,
        values=["Semua Kategori"] + CATEGORY_NAMES,
        width=160,
        height=36,
        font=font(12),
        corner_radius=10,
        border_width=1,
        border_color=BORDER_INPUT,
        fg_color=BG_SUBTLE,
        state="readonly",
    )
    category_filter.set("Semua Kategori")
    category_filter.pack(side="left", padx=4)

    status_filter = ctk.CTkComboBox(
        controls,
        values=["Semua", "Hilang", "Ditemukan", "Selesai"],
        width=130,
        height=36,
        font=font(12),
        corner_radius=10,
        border_width=1,
        border_color=BORDER_INPUT,
        fg_color=BG_SUBTLE,
        state="readonly",
    )
    status_filter.set("Semua")
    status_filter.pack(side="left", padx=(4, 12))

    results = ctk.CTkFrame(body, fg_color="transparent")
    results.pack(fill="both", expand=True, pady=8)

    def render(*_):
        for w in results.winfo_children():
            w.destroy()
        q = search.get().lower().strip()
        t = type_filter.get()
        c = category_filter.get()
        s = status_filter.get()

        filtered = [
            x
            for x in app.items
            if (t == "Semua" or x["type"] == t)
            and (c == "Semua Kategori" or x.get("category") == c)
            and (s == "Semua" or x["status"] == s)
            and (
                q
                in " ".join(
                    str(x.get(k, ""))
                    for k in [
                        "name",
                        "category",
                        "location",
                        "description",
                        "reporter",
                    ]
                ).lower()
            )
        ]
        if not filtered:
            empty_state(
                results,
                "Tidak ada laporan yang sesuai dengan pencarian.",
                icon_status="Hilang",
            )
        for item in sorted(
            filtered, key=lambda x: x.get("created_at", ""), reverse=True
        ):
            item_card(app, results, item, show_actions=True)

    search.bind("<KeyRelease>", render)
    type_filter.configure(command=render)
    category_filter.configure(command=render)
    status_filter.configure(command=render)
    render()
