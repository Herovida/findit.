from tkinter import messagebox

import customtkinter as ctk

from config import (
    BG_SUBTLE,
    BORDER_INPUT,
    PRIMARY,
    PRIMARY_HOVER,
    TEXT_PRIMARY,
)
from services.auth import load_users, register_user
from ui.fonts import font


def _build_register_fields(app, parent, on_registered):
    def add_input(label_text, placeholder, show=None):
        ctk.CTkLabel(
            parent,
            text=label_text,
            font=font(12, "bold"),
            text_color=TEXT_PRIMARY,
        ).pack(anchor="w", pady=(2, 4))
        entry = ctk.CTkEntry(
            parent,
            width=390,
            height=38,
            placeholder_text=placeholder,
            show=show,
            font=font(13),
            corner_radius=10,
            border_width=1,
            border_color=BORDER_INPUT,
            fg_color=BG_SUBTLE,
        )
        entry.pack(fill="x", pady=(0, 10))
        return entry

    name_entry = add_input("Nama Lengkap", "Contoh: Andi Wijaya")
    username_entry = add_input("Username", "Contoh: andi26 (tanpa spasi)")
    password_entry = add_input("Password", "Minimal 4 karakter", show="•")
    confirm_entry = add_input("Konfirmasi Password", "Ulangi password", show="•")

    def do_register():
        ok, title, msg = register_user(
            name_entry.get(),
            username_entry.get(),
            password_entry.get(),
            confirm_entry.get(),
        )
        if not ok:
            messagebox.showwarning(title, msg)
            return

        app.users = load_users()
        messagebox.showinfo(title, msg)
        on_registered()

    ctk.CTkButton(
        parent,
        text="Daftar Akun Mahasiswa",
        height=42,
        corner_radius=12,
        fg_color=PRIMARY,
        hover_color=PRIMARY_HOVER,
        font=font(14, "bold"),
        command=do_register,
    ).pack(fill="x", pady=(6, 0))
