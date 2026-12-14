from ui.components import empty_state, item_card, page_header


def show_my_reports(app):
    app.refresh()
    app.set_active_nav("Laporan Saya")
    app.clear_content()
    page_header(
        app,
        "Laporan Saya",
        "Daftar laporan yang Anda kirim menggunakan akun ini.",
    )
    body = app.body_frame()

    username = app.current_user.get("username") if app.current_user else None
    mine = [x for x in app.items if x.get("created_by") == username]
    if not mine:
        empty_state(
            body,
            "Anda belum memiliki laporan. Klik 'Laporkan Barang' untuk membuat laporan baru.",
            icon_status="Hilang",
        )
        return

    for item in sorted(mine, key=lambda x: x.get("created_at", ""), reverse=True):
        item_card(app, body, item, show_actions=True)
