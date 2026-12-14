import hashlib
import json
import uuid
from datetime import datetime
from tkinter import messagebox

from config import DATA_DIR, USERS_FILE


def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def default_users():
    return [
        {
            "id": "adm-001",
            "username": "admin",
            "name": "Admin Kampus",
            "password_hash": hash_password("admin123"),
            "role": "admin",
            "created_at": "2026-11-20T08:00:00",
        },
        {
            "id": "usr-001",
            "username": "mahasiswa",
            "name": "Mahasiswa Demo",
            "password_hash": hash_password("user123"),
            "role": "user",
            "created_at": "2026-11-20T08:05:00",
        },
    ]


def ensure_users_file():
    DATA_DIR.mkdir(exist_ok=True)
    if not USERS_FILE.exists():
        USERS_FILE.write_text(
            json.dumps(default_users(), indent=4, ensure_ascii=False),
            encoding="utf-8",
        )


def load_users():
    ensure_users_file()
    try:
        data = json.loads(USERS_FILE.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else default_users()
    except (json.JSONDecodeError, OSError):
        messagebox.showerror("Kesalahan Data", "File users.json tidak dapat dibaca.")
        return default_users()


def save_users(users):
    ensure_users_file()
    USERS_FILE.write_text(
        json.dumps(users, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )


def authenticate_user(username, password):
    """Memvalidasi kredensial login; mengembalikan (ok, user_atau_judul, pesan_error)."""
    clean_username = username.strip().lower()
    if not clean_username or not password:
        return False, "Data belum lengkap", "Username dan password wajib diisi."

    users = load_users()
    pw_hash = hash_password(password)
    matched = next(
        (
            u
            for u in users
            if u["username"].lower() == clean_username
            and u.get("password_hash") == pw_hash
        ),
        None,
    )
    if not matched:
        return False, "Login Gagal", "Username atau password tidak sesuai."

    return True, matched, None


def register_user(name, username, password, confirm):
    """Memvalidasi dan mendaftarkan akun baru; mengembalikan (ok, judul, pesan)."""
    clean_name = name.strip()
    clean_username = username.strip().lower()

    if not all([clean_name, clean_username, password, confirm]):
        return False, "Data belum lengkap", "Semua kolom pendaftaran wajib diisi."
    if " " in clean_username or len(clean_username) < 3:
        return (
            False,
            "Username tidak valid",
            "Username minimal 3 karakter dan tidak boleh mengandung spasi.",
        )
    if len(password) < 4:
        return False, "Password terlalu pendek", "Password minimal 4 karakter."
    if password != confirm:
        return False, "Password tidak cocok", "Konfirmasi password tidak sama."

    users = load_users()
    if any(u["username"].lower() == clean_username for u in users):
        return False, "Username sudah digunakan", "Silakan pilih username lain."

    new_user = {
        "id": f"usr-{str(uuid.uuid4())[:6]}",
        "username": clean_username,
        "name": clean_name,
        "password_hash": hash_password(password),
        "role": "user",
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }
    users.append(new_user)
    save_users(users)
    return (
        True,
        "Pendaftaran Berhasil",
        f"Akun '{clean_username}' berhasil dibuat. Silakan masuk.",
    )
