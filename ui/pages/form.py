import uuid
from datetime import datetime
from tkinter import messagebox

import customtkinter as ctk

from config import (
    BG_CARD,
    BG_SUBTLE,
    BORDER_INPUT,
    BORDER_SOFT,
    CATEGORY_NAMES,
    NEUTRAL_BG,
    NEUTRAL_HOVER,
    PRIMARY,
    PRIMARY_HOVER,
    TEXT_MUTED,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
)
from services.storage import save_items
from ui.components import _is_anonymous, page_header
from ui.fonts import font


def show_form(app, item=None):
    is_edit = item is not None
    if is_edit and not app._can_manage_item(item):
        messagebox.showwarning(
            "Akses Dibatasi",
            "Anda hanya dapat mengedit laporan milik Anda sendiri.",
        )
        return

    if is_edit:
        active_nav = "Kelola Laporan" if app.is_admin() else "Daftar Barang"
    else:
        active_nav = "Buat Laporan" if app.is_admin() else "Laporkan Barang"
    app.set_active_nav(active_nav)

    app.clear_content()
    if app.is_admin():
        subtitle = "Formulir pengelola untuk mencatat atau memperbarui data barang."
    else:
        subtitle = "Laporkan barang Anda yang hilang atau barang temuan di area kampus."
    page_header(
        app,
        "Edit Laporan" if is_edit else ("Buat Laporan" if app.is_admin() else "Laporkan Barang"),
        subtitle,
    )
    body = app.body_frame()

    form = ctk.CTkFrame(
        body,
        fg_color=BG_CARD,
        corner_radius=16,
        border_width=1,
        border_color=BORDER_SOFT,
    )
    form.pack(fill="x", padx=6, pady=6)
    form.grid_columnconfigure(1, weight=1)

    def make_label(text, row):
        lbl = ctk.CTkLabel(
            form,
            text=text,
            font=font(13, "bold"),
            text_color=TEXT_PRIMARY,
        )
        lbl.grid(row=row, column=0, sticky="w", padx=(22, 16), pady=11)
        return lbl

    make_label("Jenis laporan", 0)
    type_box = ctk.CTkComboBox(
        form,
        values=["Hilang", "Ditemukan"],
        width=260,
        height=36,
        font=font(13),
        corner_radius=10,
        border_width=1,
        border_color=BORDER_INPUT,
        fg_color=BG_SUBTLE,
        state="readonly",
    )
    type_box.grid(row=0, column=1, sticky="w", padx=(0, 22), pady=11)

    make_label("Nama barang", 1)
    name_entry = ctk.CTkEntry(
        form,
        placeholder_text="Contoh: Dompet hitam",
        height=38,
        font=font(13),
        corner_radius=10,
        border_width=1,
        border_color=BORDER_INPUT,
        fg_color=BG_SUBTLE,
    )
    name_entry.grid(row=1, column=1, sticky="ew", padx=(0, 22), pady=11)

    make_label("Kategori", 2)
    category_box = ctk.CTkComboBox(
        form,
        values=CATEGORY_NAMES,
        width=260,
        height=36,
        font=font(13),
        corner_radius=10,
        border_width=1,
        border_color=BORDER_INPUT,
        fg_color=BG_SUBTLE,
        state="readonly",
    )
    category_box.grid(row=2, column=1, sticky="w", padx=(0, 22), pady=11)

    make_label("Lokasi", 3)
    location_entry = ctk.CTkEntry(
        form,
        placeholder_text="Contoh: Gedung kuliah A",
        height=38,
        font=font(13),
        corner_radius=10,
        border_width=1,
        border_color=BORDER_INPUT,
        fg_color=BG_SUBTLE,
    )
    location_entry.grid(row=3, column=1, sticky="ew", padx=(0, 22), pady=11)

    make_label("Tanggal kejadian", 4)
    date_entry = ctk.CTkEntry(
        form,
        placeholder_text="YYYY-MM-DD",
        height=38,
        font=font(13),
        corner_radius=10,
        border_width=1,
        border_color=BORDER_INPUT,
        fg_color=BG_SUBTLE,
    )
    date_entry.grid(row=4, column=1, sticky="ew", padx=(0, 22), pady=11)
    date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))

    reporter_label = make_label("Nama pelapor", 5)
    reporter_row = ctk.CTkFrame(form, fg_color="transparent")
    reporter_row.grid(row=5, column=1, sticky="ew", padx=(0, 22), pady=11)
    reporter_row.grid_columnconfigure(0, weight=1)

    reporter_entry = ctk.CTkEntry(
        reporter_row,
        placeholder_text="Nama mahasiswa / penemu barang",
        height=38,
        font=font(13),
        corner_radius=10,
        border_width=1,
        border_color=BORDER_INPUT,
        fg_color=BG_SUBTLE,
    )
    reporter_entry.grid(row=0, column=0, sticky="ew", padx=(0, 14))

    anon_var = ctk.BooleanVar(value=False)
    last_reporter_name = [""]

    def toggle_anonymous():
        if anon_var.get():
            current_text = reporter_entry.get().strip()
            if current_text and current_text.lower() != "anonim":
                last_reporter_name[0] = current_text
            reporter_entry.configure(state="normal")
            reporter_entry.delete(0, "end")
            reporter_entry.insert(0, "Anonim")
            reporter_entry.configure(
                state="disabled", fg_color=NEUTRAL_BG, text_color=TEXT_MUTED
            )
        else:
            reporter_entry.configure(
                state="normal", fg_color=BG_SUBTLE, text_color=TEXT_PRIMARY
            )
            reporter_entry.delete(0, "end")
            if last_reporter_name[0]:
                reporter_entry.insert(0, last_reporter_name[0])

    anon_switch = ctk.CTkSwitch(
        reporter_row,
        text="Anonim",
        variable=anon_var,
        command=toggle_anonymous,
        font=font(13),
        text_color=TEXT_SECONDARY,
        progress_color=PRIMARY,
    )
    anon_switch.grid(row=0, column=1, sticky="e")

    make_label("Kontak", 6)
    contact_entry = ctk.CTkEntry(
        form,
        placeholder_text="Email, nomor kontak, atau info pengambilan (mis. Pos Satpam)",
        height=38,
        font=font(13),
        corner_radius=10,
        border_width=1,
        border_color=BORDER_INPUT,
        fg_color=BG_SUBTLE,
    )
    contact_entry.grid(row=6, column=1, sticky="ew", padx=(0, 22), pady=11)

    make_label("Deskripsi", 7)
    description = ctk.CTkTextbox(
        form,
        height=105,
        font=font(13),
        corner_radius=10,
        border_width=1,
        border_color=BORDER_INPUT,
        fg_color=BG_SUBTLE,
    )
    description.grid(row=7, column=1, sticky="ew", padx=(0, 22), pady=11)

    # Status hanya dapat dipilih bebas oleh Admin atau saat User mengedit laporannya (untuk menandai selesai)
    show_status_field = app.is_admin() or is_edit
    status_box = None
    if show_status_field:
        make_label("Status", 8)
        status_values = (
            ["Hilang", "Ditemukan", "Selesai"]
            if app.is_admin()
            else [item["type"], "Selesai"]
        )
        status_box = ctk.CTkComboBox(
            form,
            values=status_values,
            width=260,
            height=36,
            font=font(13),
            corner_radius=10,
            border_width=1,
            border_color=BORDER_INPUT,
            fg_color=BG_SUBTLE,
            state="readonly",
        )
        status_box.grid(row=8, column=1, sticky="w", padx=(0, 22), pady=(11, 20))
    else:
        ctk.CTkLabel(
            form,
            text="Status laporan otomatis disesuaikan dengan jenis laporan.",
            font=font(11),
            text_color=TEXT_MUTED,
        ).grid(row=8, column=1, sticky="w", padx=(0, 22), pady=(2, 18))

    def update_type_context(selected_type):
        if selected_type == "Ditemukan":
            reporter_label.configure(text="Nama penemu")
            reporter_entry.configure(
                placeholder_text="Nama penemu barang (atau aktifkan Anonim)"
            )
        else:
            reporter_label.configure(text="Nama pelapor")
            reporter_entry.configure(
                placeholder_text="Nama pelapor barang hilang (atau aktifkan Anonim)"
            )
        if not is_edit and status_box is not None:
            status_box.set(selected_type)

    type_box.configure(command=update_type_context)

    if is_edit:
        type_box.set(item["type"])
        update_type_context(item["type"])
        name_entry.insert(0, item["name"])
        category_box.set(item["category"])
        location_entry.insert(0, item["location"])
        date_entry.delete(0, "end")
        date_entry.insert(0, item["date"])
        if _is_anonymous(item):
            anon_var.set(True)
            toggle_anonymous()
        else:
            reporter_entry.insert(0, item.get("reporter", ""))
        contact_entry.insert(0, item["contact"])
        description.insert("1.0", item["description"])
        if status_box is not None:
            status_box.set(item["status"])
    else:
        type_box.set("Hilang")
        category_box.set("Lainnya")
        if status_box is not None:
            status_box.set("Hilang")
        if not app.is_admin() and app.current_user:
            reporter_entry.insert(0, app.current_user.get("name", ""))
            last_reporter_name[0] = app.current_user.get("name", "")
        update_type_context("Hilang")

    def submit():
        is_anon = bool(anon_var.get())
        reporter_val = "Anonim" if is_anon else reporter_entry.get().strip()
        selected_type = type_box.get().strip()
        selected_status = (
            status_box.get().strip() if status_box is not None else selected_type
        )

        values = {
            "type": selected_type,
            "name": name_entry.get().strip(),
            "category": category_box.get().strip(),
            "location": location_entry.get().strip(),
            "date": date_entry.get().strip(),
            "reporter": reporter_val,
            "is_anonymous": is_anon,
            "contact": contact_entry.get().strip(),
            "description": description.get("1.0", "end").strip(),
            "status": selected_status,
        }
        required_keys = ["name", "location", "date", "contact", "description"]
        if not is_anon:
            required_keys.append("reporter")
        if not all(values[k] for k in required_keys):
            messagebox.showwarning(
                "Data belum lengkap",
                "Semua kolom wajib diisi (atau aktifkan opsi Anonim untuk nama).",
            )
            return
        try:
            datetime.strptime(values["date"], "%Y-%m-%d")
        except ValueError:
            messagebox.showwarning(
                "Format tanggal salah", "Gunakan format YYYY-MM-DD."
            )
            return

        app.refresh()
        if is_edit:
            for old in app.items:
                if old["id"] == item["id"]:
                    old.update(values)
                    old["updated_at"] = datetime.now().isoformat(timespec="seconds")
                    break
            message = "Laporan berhasil diperbarui."
        else:
            values["id"] = str(uuid.uuid4())[:8]
            values["created_by"] = (
                app.current_user.get("username") if app.current_user else None
            )
            values["created_at"] = datetime.now().isoformat(timespec="seconds")
            values["updated_at"] = values["created_at"]
            app.items.append(values)
            message = "Laporan berhasil ditambahkan."

        save_items(app.items)
        messagebox.showinfo("Berhasil", message)
        app._home_action()

    buttons = ctk.CTkFrame(body, fg_color="transparent")
    buttons.pack(fill="x", padx=6, pady=14)
    ctk.CTkButton(
        buttons,
        text="Simpan Laporan",
        command=submit,
        height=40,
        width=165,
        corner_radius=12,
        fg_color=PRIMARY,
        hover_color=PRIMARY_HOVER,
        font=font(13, "bold"),
    ).pack(side="left")
    ctk.CTkButton(
        buttons,
        text="Batal",
        command=app.show_items if is_edit else app._home_action,
        height=40,
        width=105,
        corner_radius=12,
        fg_color=NEUTRAL_BG,
        hover_color=NEUTRAL_HOVER,
        text_color=TEXT_SECONDARY,
        font=font(13),
    ).pack(side="left", padx=10)
