from ui.components import empty_state, item_card, page_header


def show_history(app):
    app.refresh()
    app.set_active_nav("Riwayat Selesai")
    app.clear_content()
    page_header(
        app, "Riwayat Selesai", "Laporan yang statusnya sudah ditandai selesai."
    )
    body = app.body_frame()

    done = [x for x in app.items if x["status"] == "Selesai"]
    if not done:
        empty_state(
            body,
            "Belum ada laporan yang selesai.",
            icon_status="Selesai",
        )
    for item in sorted(done, key=lambda x: x.get("updated_at", ""), reverse=True):
        item_card(app, body, item, show_actions=True)
