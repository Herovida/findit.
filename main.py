import config  # noqa: F401
from services.auth import ensure_users_file
from services.storage import ensure_data_file
from ui.app import FindItApp
from ui.fonts import load_fonts

if __name__ == "__main__":
    ensure_data_file()
    ensure_users_file()
    load_fonts()
    app = FindItApp()
    app.mainloop()
