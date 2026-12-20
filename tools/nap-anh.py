#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Nạp ảnh iPhone thật vào web: tự đổi tên/đổi cỡ/đổi sang .webp đúng thư mục & phân loại màu sắc.
Cách dùng:
  1. Bỏ ảnh gốc (jpg/png/webp/avif) vào thư mục anh-goc/ (hỗ trợ cả ảnh đặt trong thư mục con như anh-goc/iphone 11/, anh-goc/iphone SX _ SR/...):
     - Ảnh Apple compare_<model>_<color>__<hash>_large.jpg -> tự động nhận diện model + màu sắc:
       + Lưu ra images/colors/<model-slug>/<color-slug>.webp (800x600, nền trắng)
       + Cập nhật ảnh đại diện mặc định images/models/<model-slug>.webp
       + Tự động tạo ảnh cho các mã máy đang bán trong images/products/<id>.webp theo đúng màu sắc trong products.json
       + Xuất file images/color-map.json chứa danh sách toàn bộ màu sắc, mã màu hex và đường dẫn ảnh của từng dòng máy
     - Hoặc ảnh đặt tên trực tiếp theo mã trong IMAGES_CAN_CHUAN_BI.md:
       + iphone-17-pro-max.jpg   -> images/models/iphone-17-pro-max.webp
       + iphone-se.jpg           -> images/models/iphone-se.webp
       + iphone-12-mini.jpg      -> images/models/iphone-12-mini.webp
       + iphone-13-mini.jpg      -> images/models/iphone-13-mini.webp
       + iphone-air.jpg          -> images/models/iphone-air.webp
       + up_13pm_256.png         -> images/products/up_13pm_256.webp
       + slide-1.jpg / slide-1-m.jpg -> images/hero/
  2. Chạy lệnh: python3 tools/nap-anh.py
Cần: pip install pillow
"""
import json, re, sys, unicodedata
from pathlib import Path
try:
    from PIL import Image, ImageOps
except ImportError:
    print("CHƯA CHẠY: chuyển ảnh cần Pillow. Chạy python -m pip install -r requirements-optional.txt; hoặc đặt ảnh WebP đã chuẩn bị vào images/products/. Không ảnh hưởng xuất bản ảnh hiện có.", file=sys.stderr)
    sys.exit(2)

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "anh-goc"
EXT = {".jpg", ".jpeg", ".png", ".webp", ".avif"}

# Bảng ánh xạ mã model từ tên file Apple sang tên dòng máy chuẩn trong gia.json và slug
APPLE_MODEL_MAP = {
    "iphonose": ("iPhone SE (2020/2022)", "iphone-se"),
    "iphonese": ("iPhone SE (2020/2022)", "iphone-se"),
    "iphonexs": ("iPhone Xs", "iphone-xs"),
    "iphonexr": ("iPhone XR", "iphone-xr"),
    "iphone11": ("iPhone 11", "iphone-11"),
    "iphone11_pro": ("iPhone 11 Pro", "iphone-11-pro"),
    "iphone11_pro_max": ("iPhone 11 Pro Max", "iphone-11-pro-max"),
    "iphone12": ("iPhone 12", "iphone-12"),
    "iphone12_mini": ("iPhone 12 mini", "iphone-12-mini"),
    "iphone12_pro": ("iPhone 12 Pro", "iphone-12-pro"),
    "iphone12_pro_max": ("iPhone 12 Pro Max", "iphone-12-pro-max"),
    "iphone13": ("iPhone 13", "iphone-13"),
    "iphone13_mini": ("iPhone 13 mini", "iphone-13-mini"),
    "iphone13_pro": ("iPhone 13 Pro", "iphone-13-pro"),
    "iphone13_pro_max": ("iPhone 13 Pro Max", "iphone-13-pro-max"),
    "iphone14": ("iPhone 14", "iphone-14"),
    "iphone14_plus": ("iPhone 14 Plus", "iphone-14-plus"),
    "iphone14_pro": ("iPhone 14 Pro", "iphone-14-pro"),
    "iphone14_pro_max": ("iPhone 14 Pro Max", "iphone-14-pro-max"),
    "iphone15": ("iPhone 15", "iphone-15"),
    "iphone15_plus": ("iPhone 15 Plus", "iphone-15-plus"),
    "iphone15_pro": ("iPhone 15 Pro", "iphone-15-pro"),
    "iphone15_pro_max": ("iPhone 15 Pro Max", "iphone-15-pro-max"),
    "iphone16": ("iPhone 16", "iphone-16"),
    "iphone16_plus": ("iPhone 16 Plus", "iphone-16-plus"),
    "iphone16_pro": ("iPhone 16 Pro", "iphone-16-pro"),
    "iphone16_pro_max": ("iPhone 16 Pro Max", "iphone-16-pro-max"),
    "iphone16e": ("iPhone 16e", "iphone-16e"),
    "iphoneair": ("iPhone Air", "iphone-air"),
    "iphone_air": ("iPhone Air", "iphone-air"),
    "iphone17": ("iPhone 17", "iphone-17"),
    "iphone17_pro": ("iPhone 17 Pro", "iphone-17-pro"),
    "iphone17_pro_max": ("iPhone 17 Pro Max", "iphone-17-pro-max"),
    "iphone17e": ("iPhone 17e", "iphone-17e"),
}

# Bảng thông tin màu sắc chuẩn Apple (Tên hiển thị tiếng Việt, mã Hex swatch, từ khóa nhận diện)
COLOR_CATALOG = {
    "black": {"name": "Đen (Black)", "short": "Đen", "hex": "#2B2D2F", "aliases": ["den", "black"]},
    "white": {"name": "Trắng (White)", "short": "Trắng", "hex": "#F5F5F7", "aliases": ["trang", "white"]},
    "green": {"name": "Xanh Lá (Green)", "short": "Xanh Lá", "hex": "#ADE0CD", "aliases": ["xanh la", "green"]},
    "yellow": {"name": "Vàng (Yellow)", "short": "Vàng", "hex": "#F9E479", "aliases": ["vang", "yellow"]},
    "purple": {"name": "Tím (Purple)", "short": "Tím", "hex": "#D1CDDA", "aliases": ["tim", "purple"]},
    "coral": {"name": "Cam San Hô (Coral)", "short": "Cam Coral", "hex": "#FF6E5A", "aliases": ["cam san ho", "coral", "cam"]},
    "red": {"name": "Đỏ (Product Red)", "short": "Đỏ", "hex": "#BA0C2F", "aliases": ["do", "red", "product red"]},
    "product_red": {"name": "Đỏ (Product Red)", "short": "Đỏ", "hex": "#BA0C2F", "aliases": ["do", "product red", "red"]},
    "gold": {"name": "Vàng Gold", "short": "Vàng Gold", "hex": "#F4E8CE", "aliases": ["vang gold", "gold"]},
    "silver": {"name": "Bạc (Silver)", "short": "Bạc", "hex": "#EBEBE3", "aliases": ["bac", "silver"]},
    "spacegrey": {"name": "Xám Không Gian (Space Gray)", "short": "Xám Space Gray", "hex": "#535150", "aliases": ["xam", "space gray", "space grey", "spacegrey"]},
    "spacegray": {"name": "Xám Không Gian (Space Gray)", "short": "Xám Space Gray", "hex": "#535150", "aliases": ["xam", "space gray", "space grey", "spacegray"]},
    "midnightgreen": {"name": "Xanh Bóng Đêm (Midnight Green)", "short": "Xanh Midnight Green", "hex": "#4E5851", "aliases": ["midnight green", "xanh bong dem", "xanh reu", "midnightgreen"]},
    "blue": {"name": "Xanh Dương (Blue)", "short": "Xanh Dương", "hex": "#276787", "aliases": ["xanh duong", "blue"]},
    "graphite": {"name": "Xám Than Chì (Graphite)", "short": "Xám Graphite", "hex": "#4C4A48", "aliases": ["graphite", "xam than chi", "xam"]},
    "pacific_blue": {"name": "Xanh Đại Dương (Pacific Blue)", "short": "Xanh Pacific Blue", "hex": "#2D4E5C", "aliases": ["pacific blue", "xanh pacific", "xanh dai duong"]},
    "midnight": {"name": "Đen Đêm (Midnight)", "short": "Đen Midnight", "hex": "#1D2327", "aliases": ["midnight", "den midnight", "den dem"]},
    "starlight": {"name": "Trắng Ánh Sao (Starlight)", "short": "Trắng Starlight", "hex": "#F0ECE3", "aliases": ["starlight", "trang starlight", "trang anh sao"]},
    "pink": {"name": "Hồng (Pink)", "short": "Hồng", "hex": "#FADDD7", "aliases": ["hong", "pink"]},
    "alpine_green": {"name": "Xanh Rừng Thông (Alpine Green)", "short": "Xanh Alpine Green", "hex": "#576856", "aliases": ["alpine green", "xanh alpine", "xanh rung thong"]},
    "sierra_blue": {"name": "Xanh Sierra Blue", "short": "Xanh Sierra Blue", "hex": "#9BB5CE", "aliases": ["sierra blue", "xanh sierra", "xanh sierra blue"]},
    "deep_purple": {"name": "Tím Deep Purple", "short": "Tím Deep Purple", "hex": "#594F63", "aliases": ["deep purple", "tim deep purple", "tim"]},
    "space_black": {"name": "Đen Không Gian (Space Black)", "short": "Đen Space Black", "hex": "#333230", "aliases": ["space black", "den space black", "den khong gian"]},
    "black_titanium": {"name": "Titan Đen", "short": "Titan Đen", "hex": "#3C3B37", "aliases": ["titan den", "black titanium"]},
    "white_titanium": {"name": "Titan Trắng", "short": "Titan Trắng", "hex": "#F2F1ED", "aliases": ["titan trang", "white titanium"]},
    "blue_titanium": {"name": "Titan Xanh", "short": "Titan Xanh", "hex": "#3D4552", "aliases": ["titan xanh", "blue titanium"]},
    "natural_titanium": {"name": "Titan Tự Nhiên", "short": "Titan tự nhiên", "hex": "#BEB8AE", "aliases": ["titan tu nhien", "natural titanium"]},
    "desert_titanium": {"name": "Titan Sa Mạc", "short": "Titan sa mạc", "hex": "#C5B4A0", "aliases": ["titan sa mac", "desert titanium"]},
    "ultramarine": {"name": "Xanh Lưu Ly (Ultramarine)", "short": "Xanh Lưu Ly", "hex": "#6C7CE5", "aliases": ["xanh luu ly", "ultramarine"]},
    "teal": {"name": "Xanh Mòng Két (Teal)", "short": "Xanh Mòng Két", "hex": "#B0D4D2", "aliases": ["xanh mong ket", "teal"]},
    "cosmic_orange": {"name": "Cam Vũ Trụ (Cosmic Orange)", "short": "Cam Vũ Trụ", "hex": "#E37338", "aliases": ["cam vu tru", "cosmic orange", "cam"]},
    "deep_blue": {"name": "Xanh Đậm (Deep Blue)", "short": "Xanh Deep Blue", "hex": "#293A52", "aliases": ["xanh dam", "deep blue", "xanh deep blue"]},
    "mist_blue": {"name": "Xanh Băng (Mist Blue)", "short": "Xanh Băng", "hex": "#BDD2E4", "aliases": ["xanh bang", "mist blue"]},
    "sage": {"name": "Xanh Xô Thơm (Sage)", "short": "Xanh Sage", "hex": "#B6C5B2", "aliases": ["xanh xo thom", "sage", "xanh sage"]},
    "lavender": {"name": "Tím Oải Hương (Lavender)", "short": "Tím Lavender", "hex": "#D8CFE6", "aliases": ["tim oai huong", "lavender", "tim lavender"]},
}

# Màu mặc định đẹp nhất cho từng dòng máy khi làm ảnh đại diện images/models/<model>.webp
PREFERRED_DEFAULT_COLOR = {
    "iphone-17-pro-max": "cosmic_orange",
    "iphone-17-pro": "cosmic_orange",
    "iphone-17": "mist_blue",
    "iphone-17e": "white",
    "iphone-air": "mist_blue",
    "iphone-16-pro-max": "desert_titanium",
    "iphone-16-pro": "natural_titanium",
    "iphone-16-plus": "ultramarine",
    "iphone-16": "ultramarine",
    "iphone-16e": "white",
    "iphone-15-pro-max": "natural_titanium",
    "iphone-15-pro": "natural_titanium",
    "iphone-15-plus": "green",
    "iphone-15": "pink",
    "iphone-14-pro-max": "deep_purple",
    "iphone-14-pro": "deep_purple",
    "iphone-14-plus": "blue",
    "iphone-14": "blue",
    "iphone-13-pro-max": "sierra_blue",
    "iphone-13-pro": "sierra_blue",
    "iphone-13": "pink",
    "iphone-13-mini": "starlight",
    "iphone-12-pro-max": "pacific_blue",
    "iphone-12-pro": "gold",
    "iphone-12": "purple",
    "iphone-12-mini": "blue",
    "iphone-11-pro-max": "midnightgreen",
    "iphone-11-pro": "spacegrey",
    "iphone-11": "white",
    "iphone-xr": "red",
    "iphone-xs": "gold",
    "iphone-se": "midnight",
}


def strip_accents(s):
    s = str(s or "").replace("đ", "d").replace("Đ", "D")
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def slug(n):
    s = strip_accents(n).lower().replace("(", " ").replace(")", " ")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def expected():
    gia = json.loads((ROOT / "gia.json").read_text(encoding="utf-8"))
    models = {slug(m).replace("-2020-2022", ""): m for m in gia.get("tradeIn", {})}
    prods = json.loads((ROOT / "products.json").read_text(encoding="utf-8")).get("products", [])
    return models, prods


def canvas_fit(im, w=800, h=600, pad=36):
    """Đặt ảnh sản phẩm vào giữa khung nền trắng chuẩn (mặc định 800x600 hoặc 800x800)."""
    im = ImageOps.exif_transpose(im)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, "white")
        bg.paste(im, mask=im.split()[3])
        im = bg
    im = im.convert("RGB")
    scale = min((w - pad * 2) / im.width, (h - pad * 2) / im.height)
    nw, nh = max(1, int(round(im.width * scale))), max(1, int(round(im.height * scale)))
    im_resized = im.resize((nw, nh), Image.LANCZOS)
    canvas = Image.new("RGB", (w, h), "white")
    canvas.paste(im_resized, ((w - nw) // 2, (h - nh) // 2))
    return canvas


def cover(im, w, h):
    return ImageOps.fit(ImageOps.exif_transpose(im).convert("RGB"), (w, h), Image.LANCZOS)


def save(im, path, q=84):
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, "WEBP", quality=q, method=6)
    print(f"  ✔ {path.relative_to(ROOT)}  ({path.stat().st_size // 1024} KB)")


def extract_model_slug_from_product_name(prod_name):
    """Nhận diện dòng máy chuẩn từ tên sản phẩm trong products.json."""
    clean = re.sub(r"\s+(64GB|128GB|256GB|512GB|1TB)\b.*$", "", str(prod_name or "").strip(), flags=re.I)
    clean = re.sub(r"\s*\(.*?\)\s*$", "", clean).strip()
    return slug(clean)


def match_color_key(color_text, available_color_keys):
    """Khớp tên màu tiếng Việt trong products.json với mã màu trong kho ảnh."""
    if not available_color_keys:
        return None
    norm = strip_accents(color_text).lower().strip()
    norm_clean = re.sub(r"[^a-z0-9\s]+", " ", norm)
    best_key = None
    best_len = -1
    for ck in available_color_keys:
        cinfo = COLOR_CATALOG.get(ck, {})
        candidates = [ck.replace("_", " "), strip_accents(cinfo.get("name", "")).lower(), strip_accents(cinfo.get("short", "")).lower()] + cinfo.get("aliases", [])
        for cand in candidates:
            cand_clean = re.sub(r"[^a-z0-9\s]+", " ", cand).strip()
            if cand_clean and cand_clean in norm_clean and len(cand_clean) > best_len:
                best_key = ck
                best_len = len(cand_clean)
    if best_key:
        return best_key
    return available_color_keys[0]



def sync_index_image_map(models_map, prods_list):
    """Tự động cập nhật CONFIG.IMAGE_MAP.models trong index.html: chỉ điền đường dẫn .webp cho ảnh có thật trên đĩa, để trống "" nếu chưa có ảnh để trình duyệt hiện thẳng SVG (0 lỗi 404)."""
    idx_path = ROOT / "index.html"
    if not idx_path.exists():
        return
    txt = idx_path.read_text(encoding="utf-8")
    for m_slug, m_title in models_map.items():
        img_p = ROOT / "images" / "models" / f"{m_slug}.webp"
        new_src = f"images/models/{m_slug}.webp" if (img_p.exists() and img_p.stat().st_size > 0) else ""
        pat = re.compile(r'("' + re.escape(m_title) + r'":\s*\{\s*src:\s*)"[^"]*"')
        txt = pat.sub(lambda m: m.group(1) + f'"{new_src}"', txt, count=1)
    idx_path.write_text(txt, encoding="utf-8")


def main():
    if not SRC.is_dir():
        SRC.mkdir()
        print("Đã tạo thư mục anh-goc/. Bỏ ảnh vào rồi chạy lại.")
        return

    models_map, prods_list = expected()
    prod_ids = {p["id"]: p for p in prods_list}

    color_registry = {}
    model_color_images = {}

    done_files = 0
    all_files = sorted([f for f in SRC.rglob("*") if f.is_file() and f.suffix.lower() in EXT])

    # Regex nhận diện tất cả các đời iPhone từ SE, XS, XR, 11..17, Air, mini, Plus, Pro, Pro Max
    apple_pat = re.compile(
        r"^compare_(iphone(?:xs|xr|se|_?air|\d+(?:e|_plus|_pro_max|_pro|_mini)?))_([a-z0-9_]+)__([a-z0-9]+)_large$",
        flags=re.I
    )

    for f in all_files:
        name = f.stem
        try:
            im = Image.open(f)
            m_apple = apple_pat.match(name)
            if m_apple:
                raw_mod = m_apple.group(1).lower()
                raw_col = m_apple.group(2).lower()
                if raw_mod in APPLE_MODEL_MAP:
                    model_title, model_slug = APPLE_MODEL_MAP[raw_mod]
                else:
                    model_slug = raw_mod.replace("_", "-")
                    model_title = models_map.get(model_slug, model_slug.replace("-", " ").title())

                col_slug = raw_col.replace("_", "-")
                cinfo = COLOR_CATALOG.get(raw_col, {
                    "name": raw_col.replace("_", " ").title(),
                    "short": raw_col.replace("_", " ").title(),
                    "hex": "#888888"
                })

                rel_out = Path("images/colors") / model_slug / f"{col_slug}.webp"
                fitted_800_600 = canvas_fit(im, 800, 600, pad=36)
                save(fitted_800_600, ROOT / rel_out, 84)
                model_color_images[(model_slug, raw_col)] = im

                if model_title not in color_registry:
                    color_registry[model_title] = {
                        "slug": model_slug,
                        "defaultColor": col_slug,
                        "colors": []
                    }
                color_registry[model_title]["colors"].append({
                    "key": raw_col,
                    "slug": col_slug,
                    "name": cinfo["name"],
                    "short": cinfo["short"],
                    "hex": cinfo["hex"],
                    "src": str(rel_out).replace("\\", "/")
                })
                done_files += 1
                continue

            # Trường hợp 2: Ảnh đặt tên trực tiếp theo SKU hoặc slug model hoặc hero
            norm_stem = slug(name).replace("-2020-2022", "")
            if name in prod_ids:
                save(canvas_fit(im, 800, 800, pad=40), ROOT / "images/products" / f"{name}.webp", 84)
                done_files += 1
            elif name in models_map or norm_stem in models_map:
                target_slug = name if name in models_map else norm_stem
                save(canvas_fit(im, 800, 600, pad=36), ROOT / "images/models" / f"{target_slug}.webp", 84)
                done_files += 1
            elif re.fullmatch(r"slide-[123]", name):
                save(cover(im, 1600, 540), ROOT / "images/hero" / f"{name}.webp", 80)
                done_files += 1
            elif re.fullmatch(r"slide-[123]-m", name):
                save(cover(im, 800, 450), ROOT / "images/hero" / f"{name}.webp", 80)
                done_files += 1
            else:
                print(f"  ? Bỏ qua '{f.name}': tên không khớp quy tắc")
        except Exception as e:
            print(f"  ✘ {f.name}: {e}")

    # Cập nhật ảnh đại diện mặc định cho từng dòng máy trong images/models/<model_slug>.webp
    for model_title, entry in color_registry.items():
        m_slug = entry["slug"]
        pref_col = PREFERRED_DEFAULT_COLOR.get(m_slug)
        avail_keys = [c["key"] for c in entry["colors"]]
        chosen_key = pref_col if pref_col in avail_keys else (avail_keys[0] if avail_keys else None)
        if chosen_key:
            chosen_slug = chosen_key.replace("_", "-")
            entry["defaultColor"] = chosen_slug
            entry["colors"].sort(key=lambda c: (0 if c["key"] == chosen_key else 1, c["name"]))
            src_im = model_color_images.get((m_slug, chosen_key))
            if src_im:
                save(canvas_fit(src_im, 800, 600, pad=36), ROOT / "images/models" / f"{m_slug}.webp", 84)

    # Tự động nạp ảnh chuẩn màu cho các sản phẩm trong products.json -> images/products/<id>.webp
    for p in prods_list:
        pid = p["id"]
        m_slug = extract_model_slug_from_product_name(p.get("name", ""))
        matched_entry = next((v for v in color_registry.values() if v["slug"] == m_slug), None)
        if matched_entry:
            avail_keys = [c["key"] for c in matched_entry["colors"]]
            ck = match_color_key(p.get("color", ""), avail_keys)
            if ck and (m_slug, ck) in model_color_images:
                src_im = model_color_images[(m_slug, ck)]
                is_new = p.get("group") == "new"
                w, h = (800, 800) if is_new else (800, 600)
                save(canvas_fit(src_im, w, h, pad=40), ROOT / "images/products" / f"{pid}.webp", 85)

    # Ghi file images/color-map.json
    if color_registry:
        cmap_path = ROOT / "images" / "color-map.json"
        cmap_path.write_text(json.dumps(color_registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"  ✔ Đã xuất bảng màu: {cmap_path.relative_to(ROOT)} ({len(color_registry)} dòng máy)")

    sync_index_image_map(models_map, prods_list)
    miss_prods = [p["id"] for p in prods_list if not (ROOT / "images/products" / f"{p['id']}.webp").exists()]
    miss_models = [m for m in models_map if not (ROOT / "images/models" / f"{m}.webp").exists()]
    print(f"\n✅ Đã xử lý {done_files} ảnh gốc sang .webp tối ưu dung lượng.")
    if miss_prods:
        print("Các mã máy bán chưa có ảnh riêng:", ", ".join(miss_prods))
    if miss_models:
        print("Các dòng máy thu cũ chưa có ảnh thật (đang dùng minh họa SVG an toàn):", ", ".join(miss_models))


if __name__ == "__main__":
    main()
