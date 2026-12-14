# FINDIT – Lost & Found Campus

Aplikasi desktop berbasis Python dan CustomTkinter untuk membantu mahasiswa dan pengelola kampus melaporkan, mencari, dan mencocokkan barang hilang di lingkungan kampus. Data disimpan secara lokal dalam format JSON.

## Struktur Folder

```text
FINDIT/
├── main.py
├── config.py
├── services/
│   ├── __init__.py
│   ├── auth.py
│   ├── storage.py
│   └── matching.py
├── ui/
│   ├── __init__.py
│   ├── app.py
│   ├── components.py
│   ├── auth/
│   │   ├── __init__.py
│   │   ├── login.py
│   │   └── register.py
│   └── pages/
│       ├── __init__.py
│       ├── user_home.py
│       ├── categories.py
│       ├── form.py
│       ├── my_reports.py
│       ├── items.py
│       ├── detail.py
│       ├── dashboard.py
│       ├── matches.py
│       ├── history.py
│       └── about.py
├── tools/
│   └── prepare_assets.py
├── requirements.txt
├── README.md
├── data/
│   ├── items.json
│   └── users.json
└── assets/
    ├── _sumber/
    ├── fonts/
    │   ├── Inter-Medium.ttf
    │   ├── Inter-Regular.ttf
    │   ├── Inter-SemiBold.ttf
    │   ├── Montserrat-Bold.ttf
    │   └── Montserrat-SemiBold.ttf
    └── images/
        ├── app_icon.ico
        ├── logo.png
        ├── categories/
        └── status/
```

## Fitur Utama

- **Login & Daftar Pengguna**: Autentikasi lokal berbasis `data/users.json` dengan pemisahan peran **Admin** dan **Mahasiswa (User)**.
  - Akun demo Admin: `admin` / `admin123`
  - Akun demo User: `mahasiswa` / `user123`
- **Tampilan Berbeda Admin vs User**:
  - **Admin**: Dashboard statistik, kelola seluruh laporan (edit, tandai selesai, hapus), pencocokan otomatis, dan riwayat selesai.
  - **User (Mahasiswa)**: Beranda khusus pelapor, pencarian kategori, buat laporan hilang/ditemukan (dengan opsi **Anonim**), daftar barang, dan halaman **Laporan Saya** untuk mengelola laporan miliknya sendiri.
- **Pencarian Berdasarkan Kategori**: Halaman **Cari Kategori** dengan kartu kategori interaktif (*Elektronik*, *Dokumen/Kartu*, *Aksesori*, *Pakaian*, *Alat Tulis*, *Kunci*, *Tas/Dompet*, *Lainnya*) lengkap dengan jumlah laporan per kategori dan filter lanjutan.
- **Pencocokan & Verifikasi**: Rekomendasi pasangan laporan Hilang dan Ditemukan dengan skor kemiripan (kategori +2, kata pada nama +2, lokasi +1; minimal skor 2/5).

## Cara Instalasi dan Menjalankan

Pastikan **Python 3.10** atau lebih baru sudah terpasang.

1. Masuk ke folder proyek `FINDIT`:
   ```bash
   cd FINDIT
   ```
2. Pasang dependency:
   ```bash
   python -m pip install -r requirements.txt
   ```
3. Jalankan aplikasi:
   ```bash
   python main.py
   ```

File `data/items.json` dan `data/users.json` dibuat otomatis jika belum tersedia.

## Catatan Keamanan & Privasi

- Gunakan data contoh saat demonstrasi. Jangan memasukkan nomor telepon atau informasi pribadi asli tanpa izin.
- Pencocokan hanya berupa rekomendasi, bukan bukti kepemilikan. Pemilik harus melakukan verifikasi sebelum barang diserahkan.
