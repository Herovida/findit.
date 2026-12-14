from tkinter import messagebox

import customtkinter as ctk

from config import (
    ADMIN_BG,
    ADMIN_TEXT,
    BG_APP,
    BG_CARD,
    BG_SUBTLE,
    BORDER_SOFT,
    DANGER_BG,
    DANGER_HOVER,
    DANGER_TEXT,
    IMAGES_DIR,
    NEUTRAL_BG,
    PRIMARY_SOFT,
    PRIMARY_SOFT_HOVER,
    PRIMARY_TEXT,
    TEXT_MUTED,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    USER_BG,
    USER_TEXT,
)
from services.auth import load_users
from services.storage import load_items
from ui.auth import login as login_view
from ui.components import make_pill
from ui.fonts import font
from ui.images import logo_image
from ui.pages import (
    about,
    categories,
    dashboard,
    detail,
    form,
    history,
    items,
    matches,
    my_reports,
    user_home,
)


class FindItApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("FINDIT | Lost & Found Campus")
        self.geometry("1220x780")
        self.minsize(1000, 660)
        self.configure(fg_color=BG_APP)
        self.after(200, self._apply_window_icon)

        self.items = load_items()
        self.users = load_users()
        self.current_user = None
        self.current_page = "Dashboard"
        self.selected_item_id = None
        self.selected_category = "Semua"
        self.nav_buttons = {}
        self.detail_window = None
        self.sidebar = None
        self.divider = None
        self.content = None

        self.show_login_screen()

    def _apply_window_icon(self):
        icon_path = IMAGES_DIR / "app_icon.ico"
        if icon_path.is_file():
            try:
                self.iconbitmap(str(icon_path))
            except Exception:
                pass

    # ------------------------------------------------------------------
    # Autentikasi & Kontrol Peran
    # ------------------------------------------------------------------
    def _clear_root(self):
        if self.detail_window is not None and self.detail_window.winfo_exists():
            self.detail_window.destroy()
        for widget in self.winfo_children():
            widget.destroy()
        self.sidebar = None
        self.divider = None
        self.content = None
        self.nav_buttons = {}

    def show_login_screen(self, initial_tab="login"):
        login_view.show_login_screen(self, initial_tab=initial_tab)

    def login_success(self, user):
        self.current_user = user
        self.selected_category = "Semua"
        self._build_main_shell()
        if self.is_admin():
            self.show_dashboard()
        else:
            self.show_user_home()

    def logout(self):
        if not messagebox.askyesno("Keluar", "Keluar dari akun saat ini?"):
            return
        self.show_login_screen()

    def is_admin(self):
        return bool(self.current_user and self.current_user.get("role") == "admin")

    def _can_manage_item(self, item):
        if self.is_admin():
            return True
        if not self.current_user:
            return False
        return item.get("created_by") == self.current_user.get("username")

    # ------------------------------------------------------------------
    # Shell Utama & Navigasi Berbasis Peran
    # ------------------------------------------------------------------
    def _build_main_shell(self):
        self._clear_root()
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=0)
        self.grid_columnconfigure(2, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = ctk.CTkFrame(
            self, width=240, corner_radius=0, fg_color=BG_CARD
        )
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        self.divider = ctk.CTkFrame(
            self, width=1, corner_radius=0, fg_color=BORDER_SOFT
        )
        self.divider.grid(row=0, column=1, sticky="ns")

        self.content = ctk.CTkFrame(self, corner_radius=0, fg_color=BG_APP)
        self.content.grid(row=0, column=2, sticky="nsew")
        self.content.grid_rowconfigure(1, weight=1)
        self.content.grid_columnconfigure(0, weight=1)

        self.build_sidebar()

    def build_sidebar(self):
        brand = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        brand.pack(fill="x", padx=18, pady=(24, 16))

        brand_top = ctk.CTkFrame(brand, fg_color="transparent")
        brand_top.pack(fill="x")

        logo = logo_image(40)
        if logo is not None:
            ctk.CTkLabel(brand_top, text="", image=logo).pack(
                side="left", padx=(0, 10)
            )

        ctk.CTkLabel(
            brand_top,
            text="FINDIT",
            font=font(26, "bold", heading=True),
            text_color=PRIMARY_TEXT,
        ).pack(side="left")

        role_text = "PANEL ADMIN" if self.is_admin() else "PORTAL MAHASISWA"
        role_bg = ADMIN_BG if self.is_admin() else USER_BG
        role_fg = ADMIN_TEXT if self.is_admin() else USER_TEXT
        make_pill(brand, role_text, role_bg, role_fg).pack(
            anchor="w", pady=(8, 0)
        )

        if self.is_admin():
            menu = [
                ("◉", "Dashboard", self.show_dashboard),
                ("⊞", "Cari Kategori", self.show_categories),
                ("☰", "Kelola Laporan", self.show_items),
                ("＋", "Buat Laporan", self.show_form),
                ("⇄", "Pencocokan", self.show_matches),
                ("✓", "Riwayat Selesai", self.show_history),
                ("ⓘ", "Tentang", self.show_about),
            ]
        else:
            menu = [
                ("◉", "Beranda", self.show_user_home),
                ("⊞", "Cari Kategori", self.show_categories),
                ("＋", "Laporkan Barang", self.show_form),
                ("☰", "Daftar Barang", self.show_items),
                ("★", "Laporan Saya", self.show_my_reports),
                ("ⓘ", "Tentang", self.show_about),
            ]

        for icon, label, command in menu:
            btn = ctk.CTkButton(
                self.sidebar,
                text=f" {icon}   {label}",
                anchor="w",
                height=41,
                corner_radius=12,
                fg_color="transparent",
                text_color=TEXT_SECONDARY,
                hover_color=NEUTRAL_BG,
                font=font(14, "normal"),
                command=command,
            )
            btn.pack(fill="x", padx=14, pady=3)
            self.nav_buttons[label] = btn

        # Kartu informasi akun + tombol keluar di bawah sidebar
        account_card = ctk.CTkFrame(
            self.sidebar,
            fg_color=BG_SUBTLE,
            corner_radius=14,
            border_width=1,
            border_color=BORDER_SOFT,
        )
        account_card.pack(side="bottom", fill="x", padx=14, pady=16)

        user_name = self.current_user.get("name", "-") if self.current_user else "-"
        user_handle = (
            f"@{self.current_user.get('username', '')}" if self.current_user else ""
        )
        ctk.CTkLabel(
            account_card,
            text=user_name,
            font=font(13, "bold"),
            text_color=TEXT_PRIMARY,
            wraplength=180,
            justify="left",
        ).pack(anchor="w", padx=12, pady=(10, 0))
        ctk.CTkLabel(
            account_card,
            text=user_handle,
            font=font(11),
            text_color=TEXT_MUTED,
        ).pack(anchor="w", padx=12, pady=(0, 8))

        ctk.CTkButton(
            account_card,
            text="Keluar",
            height=32,
            corner_radius=9,
            fg_color=DANGER_BG,
            hover_color=DANGER_HOVER,
            text_color=DANGER_TEXT,
            font=font(12, "bold"),
            command=self.logout,
        ).pack(fill="x", padx=10, pady=(0, 10))

    def set_active_nav(self, active_label):
        self.current_page = active_label
        for label, btn in self.nav_buttons.items():
            if label == active_label:
                btn.configure(
                    fg_color=PRIMARY_SOFT,
                    text_color=PRIMARY_TEXT,
                    hover_color=PRIMARY_SOFT_HOVER,
                    font=font(14, "bold"),
                )
            else:
                btn.configure(
                    fg_color="transparent",
                    text_color=TEXT_SECONDARY,
                    hover_color=NEUTRAL_BG,
                    font=font(14, "normal"),
                )

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def body_frame(self):
        body = ctk.CTkScrollableFrame(self.content, fg_color="transparent")
        body.grid(row=1, column=0, sticky="nsew", padx=24, pady=(0, 20))
        return body

    def refresh(self):
        self.items = load_items()

    def _home_action(self):
        if self.is_admin():
            self.show_dashboard()
        else:
            self.show_user_home()

    def _reload_current_page(self):
        mapping = {
            "Dashboard": self.show_dashboard,
            "Beranda": self.show_user_home,
            "Cari Kategori": self.show_categories,
            "Kelola Laporan": self.show_items,
            "Daftar Barang": self.show_items,
            "Laporan Saya": self.show_my_reports,
            "Pencocokan": self.show_matches,
            "Riwayat Selesai": self.show_history,
        }
        fn = mapping.get(self.current_page, self._home_action)
        fn()

    # ------------------------------------------------------------------
    # Delegasi Halaman
    # ------------------------------------------------------------------
    def show_dashboard(self):
        dashboard.show_dashboard(self)

    def show_user_home(self):
        user_home.show_user_home(self)

    def show_categories(self, initial_category=None):
        categories.show_categories(self, initial_category=initial_category)

    def show_form(self, item=None):
        form.show_form(self, item=item)

    def show_items(self):
        items.show_items(self)

    def show_my_reports(self):
        my_reports.show_my_reports(self)

    def show_detail(self, item):
        detail.show_detail(self, item)

    def delete_item(self, item):
        detail.delete_item(self, item)

    def mark_done(self, item):
        detail.mark_done(self, item)

    def show_matches(self):
        matches.show_matches(self)

    def show_history(self):
        history.show_history(self)

    def show_about(self):
        about.show_about(self)
