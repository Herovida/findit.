"""Script satu kali untuk mengonversi aset sumber JPG menjadi PNG dan ICO."""

from collections import deque
from pathlib import Path

from PIL import Image

ROOT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT_DIR / "assets" / "_sumber"
OUT_IMAGES = ROOT_DIR / "assets" / "images"
OUT_CATEGORIES = OUT_IMAGES / "categories"
OUT_STATUS = OUT_IMAGES / "status"

CATEGORY_MAP = {
    "kategori-elektronik.jpg": "elektronik.png",
    "kategori-dokumen.jpg": "dokumen.png",
    "kategori-aksesoris.jpg": "aksesoris.png",
    "kategori-pakaian.jpg": "pakaian.png",
    "kategori-alattulis.jpg": "alattulis.png",
    "kategori-kunci.jpg": "kunci.png",
    "kategori-dompet.jpg": "dompet.png",
    "kategori-lainnya.jpg": "lainnya.png",
}

STATUS_MAP = {
    "status-hilang.jpg": "hilang.png",
    "status-ditemukan.jpg": "ditemukan.png",
    "status-selesai.jpg": "selesai.png",
}


def _crop_square_content(img: Image.Image, threshold: int = 248, pad: int = 12) -> Image.Image:
    """Memangkas margin putih kosong di luar kotak ikon agar ukuran tampil proporsional."""
    rgb = img.convert("RGB")
    w, h = rgb.size
    px = rgb.load()
    min_x, min_y, max_x, max_y = w, h, -1, -1

    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            if r < threshold or g < threshold or b < threshold:
                if x < min_x:
                    min_x = x
                if y < min_y:
                    min_y = y
                if x > max_x:
                    max_x = x
                if y > max_y:
                    max_y = y

    if max_x < min_x or max_y < min_y:
        return img

    bw = max_x - min_x + 1
    bh = max_y - min_y + 1
    side = max(bw, bh) + pad * 2
    cx = (min_x + max_x) // 2
    cy = (min_y + max_y) // 2
    left = max(0, cx - side // 2)
    top = max(0, cy - side // 2)
    right = min(w, left + side)
    bottom = min(h, top + side)
    return img.crop((left, top, right, bottom))


def _transparent_outer_white(img: Image.Image, white_cutoff: int = 246) -> Image.Image:
    """Flood-fill latar putih luar dari keempat sudut menjadi transparan."""
    rgba = img.convert("RGBA")
    w, h = rgba.size
    px = rgba.load()
    visited = [[False] * w for _ in range(h)]
    queue = deque()

    for sx, sy in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
        r, g, b, _ = px[sx, sy]
        if r >= white_cutoff and g >= white_cutoff and b >= white_cutoff:
            visited[sy][sx] = True
            queue.append((sx, sy))

    while queue:
        x, y = queue.popleft()
        px[x, y] = (255, 255, 255, 0)
        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= nx < w and 0 <= ny < h and not visited[ny][nx]:
                r, g, b, _ = px[nx, ny]
                if r >= white_cutoff and g >= white_cutoff and b >= white_cutoff:
                    visited[ny][nx] = True
                    queue.append((nx, ny))

    return rgba


def process_image(src_path: Path, dst_path: Path, size: int) -> Image.Image:
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src_path) as im:
        cropped = _crop_square_content(im)
        transparent = _transparent_outer_white(cropped)
        resized = transparent.resize((size, size), Image.Resampling.LANCZOS)
        resized.save(dst_path, format="PNG")
        return resized


def main():
    if not SRC_DIR.exists():
        raise FileNotFoundError(f"Folder sumber tidak ditemukan: {SRC_DIR}")

    logo_src = SRC_DIR / "logoAPLIKASI.jpg"
    if logo_src.exists():
        logo_png = process_image(logo_src, OUT_IMAGES / "logo.png", 512)
        logo_png.save(
            OUT_IMAGES / "app_icon.ico",
            format="ICO",
            sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)],
        )
        print("OK: logo.png & app_icon.ico")

    for src_name, dst_name in CATEGORY_MAP.items():
        src = SRC_DIR / src_name
        if src.exists():
            process_image(src, OUT_CATEGORIES / dst_name, 256)
            print(f"OK: categories/{dst_name}")

    for src_name, dst_name in STATUS_MAP.items():
        src = SRC_DIR / src_name
        if src.exists():
            process_image(src, OUT_STATUS / dst_name, 256)
            print(f"OK: status/{dst_name}")


if __name__ == "__main__":
    main()
