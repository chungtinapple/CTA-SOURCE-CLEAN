#!/usr/bin/env python3
"""Kiểm ZIP, giải nén an toàn và đối chiếu manifest; không chạy mã trong gói.
Dùng: python tools/kiem-tra-goi.py DUONG_DAN.zip [--out THU_MUC_MOI]
Không dùng để chứng nhận quyền Google, thanh toán hoặc an ninh toàn diện.
"""
from __future__ import annotations
import argparse, hashlib, json, stat, sys, tempfile, zipfile
from pathlib import Path, PurePosixPath

MAX_TOTAL = 2 * 1024**3
MAX_FILE = 256 * 1024**2

def digest(path: Path) -> str:
    with path.open('rb') as handle:
        return hashlib.file_digest(handle, 'sha256').hexdigest()

def safe_name(name: str) -> PurePosixPath:
    p = PurePosixPath(name)
    if not name or '\\' in name or p.is_absolute() or any(x in ('..', '') or ':' in x for x in p.parts):
        raise ValueError('Đường dẫn ZIP không an toàn: ' + name)
    return p

def verify_manifest(root: Path, filename: str) -> int:
    doc = json.loads((root / filename).read_text(encoding='utf-8'))
    files = doc.get('files')
    if not isinstance(files, dict) or not files:
        raise ValueError('Manifest không có danh sách tệp.')
    actual = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
    if actual != set(files) | {filename}:
        raise ValueError('Có tệp thừa hoặc thiếu so với ' + filename)
    for name, expected in files.items():
        safe_name(name)
        if not isinstance(expected, str) or digest(root / name) != expected:
            raise ValueError('Sai SHA-256: ' + name)
    return len(files)

def verify(archive: Path, destination: Path) -> dict:
    if destination.exists():
        raise ValueError('Thư mục giải nén phải chưa tồn tại để tránh ghi đè.')
    with zipfile.ZipFile(archive) as z:
        members = z.infolist()
        if not members or len(members) > 20000:
            raise ValueError('ZIP rỗng hoặc quá nhiều tệp.')
        seen = set(); total = 0
        for entry in members:
            p = safe_name(entry.filename)
            key = str(p).casefold()
            if key in seen:
                raise ValueError('Tên tệp trùng hoặc xung đột hoa/thường: ' + entry.filename)
            seen.add(key)
            if stat.S_ISLNK(entry.external_attr >> 16):
                raise ValueError('Không giải nén symlink.')
            total += entry.file_size
            if entry.file_size > MAX_FILE or total > MAX_TOTAL:
                raise ValueError('Gói vượt giới hạn dung lượng kiểm tra.')
        bad = z.testzip()
        if bad:
            raise ValueError('Sai CRC: ' + bad)
        destination.mkdir(parents=True)
        for entry in members:
            p = destination.joinpath(*safe_name(entry.filename).parts)
            if entry.is_dir():
                p.mkdir(parents=True, exist_ok=True)
            else:
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(z.read(entry))
    roots = list(destination.iterdir())
    if len(roots) != 1 or not roots[0].is_dir():
        raise ValueError('ZIP phải có đúng một thư mục gốc.')
    root = roots[0]
    if root.name == 'ban-dang':
        verified = verify_manifest(root, 'BUILD-MANIFEST.json')
        kind = 'PUBLIC-BUILD'
    elif root.name == 'CHUNG-TIN-APPLE-2.0':
        verified = verify_manifest(root, 'SOURCE-MANIFEST.json')
        verify_manifest(root / 'ban-dang', 'BUILD-MANIFEST.json')
        required = ['index.html', 'integrations/google-apps-script.gs', 'integrations/Portal.html',
                    'tools/xuat-ban.py', 'tools/dong-goi.py', 'tests/backend.cjs', 'README-TRIEN-KHAI.md']
        if any(not (root / p).is_file() for p in required):
            raise ValueError('Thiếu thành phần nguồn bắt buộc.')
        kind = 'FULL-SOURCE'
    else:
        raise ValueError('Tên thư mục gốc không phải gói Chung Tín Apple 2.0.')
    return {'status': 'PASS', 'kind': kind, 'root': root.name,
            'files': sum(p.is_file() for p in root.rglob('*')), 'uncompressedBytes': total,
            'manifestVerifiedFiles': verified, 'crc': 'PASS', 'sha256': digest(archive),
            'liveServicesVerified': False}

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('zip', type=Path)
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    try:
        if args.out:
            report = verify(args.zip, args.out)
        else:
            with tempfile.TemporaryDirectory(prefix='ctapple-zip-') as tmp:
                report = verify(args.zip, Path(tmp) / 'extracted')
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0
    except (ValueError, OSError, zipfile.BadZipFile, KeyError) as error:
        print('FAIL: ' + str(error), file=sys.stderr)
        return 1

if __name__ == '__main__':
    sys.exit(main())
