import customtkinter as ctk

from config import (
    BG_CARD,
    BG_SUBTLE,
    BORDER_INPUT,
    BORDER_SOFT,
    CATEGORIES,
    CATEGORY_NAMES,
    NEUTRAL_BG,
    NEUTRAL_HOVER,
    PRIMARY,
    PRIMARY_HOVER,
    PRIMARY_SOFT,
    TEXT_MUTED,
    TEXT_ON_PRIMARY,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
)
from ui.components import (
    category_badge,
    empty_state,
    item_card,
    make_pill,
    page_header,
)
from ui.fonts import font


def show_categories(app, initial_category=None):
    app.refresh()
    if initial_category is not None:
        app.selected_category = initial_category
    app.set_active_nav("Cari Kategori")
    app.clear_content()
    page_header(
        app,
        "Cari Berdasarkan Kategori",
        "Pilih kategori barang yang tersedia untuk melihat laporan terkait dengan cepat.",
    )
    body = app.body_frame()

    # Hitung jumlah laporan per kategori
    counts = {name: 0 for name in CATEGORY_NAMES}
    for item in app.items:
        cat = item.get("category", "Lainnya")
        if cat in counts:
            counts[cat] += 1
        else:
            counts["Lainnya"] += 1

    grid_wrap = ctk.CTkFrame(body, fg_color="transparent")
    grid_wrap.pack(fill="x", pady=(4, 10))
    grid_wrap.grid_columnconfigure((0, 1, 2, 3), weight=1)

    category_cards = {}

    # Baris filter tambahan (Semua Kategori + pencarian teks + jenis + status aktif)
    filter_bar = ctk.CTkFrame(
        body,
        fg_color=BG_CARD,
        corner_radius=14,
        border_width=1,
        border_color=BORDER_SOFT,
    )
    filter_bar.pack(fill="x", padx=6, pady=(4, 8))

    all_cat_btn = ctk.CTkButton(
        filter_bar,
        text=f"Semua ({len(app.items)})",
        width=120,
        height=36,
        corner_radius=10,
        font=font(12, "bold"),
    )
    all_cat_btn.pack(side="left", padx=(12, 6), pady=12)

    search_entry = ctk.CTkEntry(
        filter_bar,
        placeholder_text="Cari nama barang, lokasi, atau deskripsi...",
        height=38,
        font=font(13),
        corner_radius=10,
        border_width=1,
        border_color=BORDER_INPUT,
        fg_color=BG_SUBTLE,
    )
    search_entry.pack(side="left", fill="x", expand=True, padx=6, pady=12)

    type_filter = ctk.CTkComboBox(
        filter_bar,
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

    status_filter = ctk.CTkComboBox(
        filter_bar,
        values=["Aktif Saja", "Semua", "Selesai"],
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

    result_header = ctk.CTkLabel(
        body,
        text="",
        font=font(16, "bold", heading=True),
        text_color=TEXT_PRIMARY,
    )
    result_header.pack(anchor="w", padx=8, pady=(10, 4))

    results = ctk.CTkFrame(body, fg_color="transparent")
    results.pack(fill="both", expand=True, pady=(0, 8))

    def refresh_category_styles():
        if app.selected_category == "Semua":
            all_cat_btn.configure(
                fg_color=PRIMARY,
                hover_color=PRIMARY_HOVER,
                text_color=TEXT_ON_PRIMARY,
            )
        else:
            all_cat_btn.configure(
                fg_color=NEUTRAL_BG,
                hover_color=NEUTRAL_HOVER,
                text_color=TEXT_SECONDARY,
            )
        for cat_name, card_widget in category_cards.items():
            if app.selected_category == cat_name:
                card_widget.configure(
                    fg_color=PRIMARY_SOFT, border_color=PRIMARY, border_width=2
                )
            else:
                card_widget.configure(
                    fg_color=BG_CARD, border_color=BORDER_SOFT, border_width=1
                )

    def render_results(*_):
        refresh_category_styles()
        for w in results.winfo_children():
            w.destroy()

        q = search_entry.get().lower().strip()
        t = type_filter.get()
        st = status_filter.get()
        cat = app.selected_category

        filtered = [
            x
            for x in app.items
            if (cat == "Semua" or x.get("category") == cat)
            and (t == "Semua" or x.get("type") == t)
            and (
                st == "Semua"
                or (st == "Aktif Saja" and x.get("status") != "Selesai")
                or (st == "Selesai" and x.get("status") == "Selesai")
            )
            and (
                q
                in " ".join(
                    str(x.get(k, ""))
                    for k in ["name", "location", "description", "reporter"]
                ).lower()
            )
        ]

        cat_label = "Semua Kategori" if cat == "Semua" else f"Kategori: {cat}"
        result_header.configure(text=f"{cat_label} ({len(filtered)} laporan)")

        if not filtered:
            empty_state(
                results,
                f"Belum ada laporan yang cocok pada {cat_label.lower()}.",
                icon_status="Hilang",
            )
        else:
            for item in sorted(
                filtered, key=lambda x: x.get("created_at", ""), reverse=True
            ):
                item_card(app, results, item, show_actions=True)

    def select_category(cat_name):
        app.selected_category = cat_name
        render_results()

    all_cat_btn.configure(command=lambda: select_category("Semua"))

    # Bangun 8 kartu kategori yang dapat diklik (gambar kategori + fallback emoji)
    for idx, (cat_name, _emoji, _badge_bg, _badge_fg) in enumerate(CATEGORIES):
        row, col = divmod(idx, 4)
        card = ctk.CTkFrame(
            grid_wrap,
            fg_color=BG_CARD,
            corner_radius=14,
            border_width=1,
            border_color=BORDER_SOFT,
            cursor="hand2",
        )
        card.grid(row=row, column=col, sticky="nsew", padx=6, pady=6)
        category_cards[cat_name] = card

        top_row = ctk.CTkFrame(card, fg_color="transparent")
        top_row.pack(fill="x", padx=14, pady=(14, 8))

        icon_widget = category_badge(top_row, cat_name, size=44)
        icon_widget.pack(side="left")

        cnt = counts[cat_name]
        count_pill = make_pill(
            top_row, f"{cnt}", NEUTRAL_BG, TEXT_SECONDARY
        )
        count_pill.pack(side="right", anchor="n")

        name_lbl = ctk.CTkLabel(
            card,
            text=cat_name,
            font=font(14, "bold", heading=True),
            text_color=TEXT_PRIMARY,
        )
        name_lbl.pack(anchor="w", padx=14)

        sub_lbl = ctk.CTkLabel(
            card,
            text=f"{cnt} laporan tercatat" if cnt else "Belum ada laporan",
            font=font(11),
            text_color=TEXT_MUTED,
        )
        sub_lbl.pack(anchor="w", padx=14, pady=(2, 14))

        # Bind klik pada card dan seluruh child-nya
        def bind_click(widget, target=cat_name):
            widget.bind("<Button-1>", lambda _e, c=target: select_category(c))
            for child in widget.winfo_children():
                bind_click(child, target)

        bind_click(card, cat_name)

    search_entry.bind("<KeyRelease>", render_results)
    type_filter.configure(command=render_results)
    status_filter.configure(command=render_results)
    render_results()
