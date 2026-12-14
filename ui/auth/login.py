from tkinter import messagebox

import customtkinter as ctk

from config import (
    ADMIN_BG,
    ADMIN_HOVER,
    ADMIN_TEXT,
    BG_APP,
    BG_CARD,
    BG_SUBTLE,
    BORDER_INPUT,
    BORDER_SOFT,
    NEUTRAL_BG,
    NEUTRAL_HOVER,
    PRIMARY,
    PRIMARY_HOVER,
    PRIMARY_SOFT,
    PRIMARY_TEXT,
    TEXT_MUTED,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    USER_BG,
    USER_HOVER,
    USER_TEXT,
)
from services.auth import authenticate_user, load_users
from ui.auth.register import _build_register_fields
from ui.components import make_pill
from ui.fonts import font
from ui.images import logo_image


def show_login_screen(app, initial_tab="login"):
    app._clear_root()
    app.current_user = None
    app.grid_columnconfigure(0, weight=1)
    app.grid_columnconfigure(1, weight=0)
    app.grid_columnconfigure(2, weight=0)
    app.grid_rowconfigure(0, weight=1)

    wrapper = ctk.CTkFrame(app, fg_color=BG_APP, corner_radius=0)
    wrapper.grid(row=0, column=0, sticky="nsew")
    wrapper.grid_columnconfigure(0, weight=1)
    wrapper.grid_rowconfigure(0, weight=1)

    card = ctk.CTkFrame(
        wrapper,
        width=460,
        fg_color=BG_CARD,
        corner_radius=20,
        border_width=1,
        border_color=BORDER_SOFT,
    )
    card.grid(row=0, column=0, padx=24, pady=24)
    card.grid_columnconfigure(0, weight=1)

    header = ctk.CTkFrame(card, fg_color="transparent")
    header.pack(fill="x", padx=30, pady=(26, 12))

    logo = logo_image(88)
    if logo is not None:
        ctk.CTkLabel(header, text="", image=logo).pack(anchor="w", pady=(0, 8))

    ctk.CTkLabel(
        header,
        text="FINDIT",
        font=font(28, "bold", heading=True),
        text_color=PRIMARY_TEXT,
    ).pack(anchor="w")
    make_pill(
        header, "LOST & FOUND CAMPUS", PRIMARY_SOFT, PRIMARY_TEXT
    ).pack(anchor="w", pady=(4, 10))
    ctk.CTkLabel(
        header,
        text="Masuk sebagai Mahasiswa atau Admin untuk melaporkan dan mencari barang.",
        font=font(13),
        text_color=TEXT_MUTED,
        wraplength=390,
        justify="left",
    ).pack(anchor="w")

    tabs = ctk.CTkFrame(card, fg_color=NEUTRAL_BG, corner_radius=12)
    tabs.pack(fill="x", padx=30, pady=(6, 14))
    tabs.grid_columnconfigure((0, 1), weight=1)

    form_container = ctk.CTkFrame(card, fg_color="transparent")
    form_container.pack(fill="x", padx=30, pady=(0, 24))

    mode_var = ctk.StringVar(value=initial_tab)

    login_tab_btn = ctk.CTkButton(
        tabs,
        text="Masuk",
        height=36,
        corner_radius=10,
        font=font(13, "bold"),
    )
    login_tab_btn.grid(row=0, column=0, sticky="ew", padx=4, pady=4)

    register_tab_btn = ctk.CTkButton(
        tabs,
        text="Daftar Akun",
        height=36,
        corner_radius=10,
        font=font(13, "bold"),
    )
    register_tab_btn.grid(row=0, column=1, sticky="ew", padx=4, pady=4)

    def render_auth_form(mode):
        mode_var.set(mode)
        for w in form_container.winfo_children():
            w.destroy()

        if mode == "login":
            login_tab_btn.configure(
                fg_color=BG_CARD, text_color=PRIMARY_TEXT, hover_color=BG_CARD
            )
            register_tab_btn.configure(
                fg_color="transparent",
                text_color=TEXT_MUTED,
                hover_color=NEUTRAL_HOVER,
            )
            _build_login_fields(app, form_container)
        else:
            register_tab_btn.configure(
                fg_color=BG_CARD, text_color=PRIMARY_TEXT, hover_color=BG_CARD
            )
            login_tab_btn.configure(
                fg_color="transparent",
                text_color=TEXT_MUTED,
                hover_color=NEUTRAL_HOVER,
            )
            _build_register_fields(
                app, form_container, on_registered=lambda: render_auth_form("login")
            )

    login_tab_btn.configure(command=lambda: render_auth_form("login"))
    register_tab_btn.configure(command=lambda: render_auth_form("register"))
    render_auth_form(initial_tab)


def _build_login_fields(app, parent):
    ctk.CTkLabel(
        parent,
        text="Username",
        font=font(12, "bold"),
        text_color=TEXT_PRIMARY,
    ).pack(anchor="w", pady=(4, 4))
    username_entry = ctk.CTkEntry(
        parent,
        width=390,
        height=40,
        placeholder_text="Masukkan username",
        font=font(13),
        corner_radius=10,
        border_width=1,
        border_color=BORDER_INPUT,
        fg_color=BG_SUBTLE,
    )
    username_entry.pack(fill="x", pady=(0, 12))

    ctk.CTkLabel(
        parent,
        text="Password",
        font=font(12, "bold"),
        text_color=TEXT_PRIMARY,
    ).pack(anchor="w", pady=(0, 4))
    password_entry = ctk.CTkEntry(
        parent,
        width=390,
        height=40,
        placeholder_text="Masukkan password",
        show="•",
        font=font(13),
        corner_radius=10,
        border_width=1,
        border_color=BORDER_INPUT,
        fg_color=BG_SUBTLE,
    )
    password_entry.pack(fill="x", pady=(0, 8))

    show_pw_var = ctk.BooleanVar(value=False)

    def toggle_pw():
        password_entry.configure(show="" if show_pw_var.get() else "•")

    ctk.CTkCheckBox(
        parent,
        text="Tampilkan password",
        variable=show_pw_var,
        command=toggle_pw,
        font=font(12),
        text_color=TEXT_MUTED,
        checkbox_width=18,
        checkbox_height=18,
    ).pack(anchor="w", pady=(2, 16))

    def do_login(*_):
        ok, result, err_msg = authenticate_user(
            username_entry.get(), password_entry.get()
        )
        if not ok:
            if result == "Data belum lengkap":
                messagebox.showwarning(result, err_msg)
            else:
                messagebox.showerror(result, err_msg)
            return

        app.users = load_users()
        app.login_success(result)

    password_entry.bind("<Return>", do_login)
    username_entry.bind("<Return>", lambda *_: password_entry.focus())

    ctk.CTkButton(
        parent,
        text="Masuk ke Aplikasi",
        height=42,
        corner_radius=12,
        fg_color=PRIMARY,
        hover_color=PRIMARY_HOVER,
        font=font(14, "bold"),
        command=do_login,
    ).pack(fill="x", pady=(0, 14))

    demo_box = ctk.CTkFrame(parent, fg_color=BG_SUBTLE, corner_radius=12)
    demo_box.pack(fill="x")
    ctk.CTkLabel(
        demo_box,
        text="Akun Demo (Klik untuk isi cepat):",
        font=font(11, "bold"),
        text_color=TEXT_SECONDARY,
    ).pack(anchor="w", padx=12, pady=(10, 6))

    quick_row = ctk.CTkFrame(demo_box, fg_color="transparent")
    quick_row.pack(fill="x", padx=10, pady=(0, 10))
    quick_row.grid_columnconfigure((0, 1), weight=1)

    def fill_demo(u, p):
        username_entry.delete(0, "end")
        username_entry.insert(0, u)
        password_entry.delete(0, "end")
        password_entry.insert(0, p)

    ctk.CTkButton(
        quick_row,
        text="Admin (admin / admin123)",
        height=32,
        corner_radius=8,
        fg_color=ADMIN_BG,
        hover_color=ADMIN_HOVER,
        text_color=ADMIN_TEXT,
        font=font(11, "bold"),
        command=lambda: fill_demo("admin", "admin123"),
    ).grid(row=0, column=0, sticky="ew", padx=(0, 4))

    ctk.CTkButton(
        quick_row,
        text="User (mahasiswa / user123)",
        height=32,
        corner_radius=8,
        fg_color=USER_BG,
        hover_color=USER_HOVER,
        text_color=USER_TEXT,
        font=font(11, "bold"),
        command=lambda: fill_demo("mahasiswa", "user123"),
    ).grid(row=0, column=1, sticky="ew", padx=(4, 0))
