#!/usr/bin/env python3
"""Tambah satu buku ke katalog Rak Baca, dengan pemeriksaan wajib.

  python3 rak-baca/tambah.py pdf   ID_ARCHIVE "nama berkas.pdf" data.json
  python3 rak-baca/tambah.py teks  buku.json data.json
  python3 rak-baca/tambah.py cek

data.json: {"id","judul","penulis","tahun","bahasa","ket","sumber",
            "hak": [{"nama","peran","wafat","bukti"}, ...]}
"hak" memuat SEMUA pencipta (penulis, penerjemah, penyunting, ilustrator).
Bila buku itu tidak menyebut nama penciptanya, atau isinya peraturan pemerintah:
            "hak": [{"nama","peran","dasar": "anonim" atau "peraturan","terbit": tahun,"bukti"}]
buku.json: [{"t": judul bab, "p": [paragraf, ...]}, ...]
Tidak ada yang ditulis bila satu pemeriksaan gagal.
"""
import json, re, sys, urllib.parse, urllib.request
from datetime import date
from pathlib import Path

DIR = Path(__file__).resolve().parent
KATALOG = DIR / "katalog.json"
MAKS_PDF = 40_000_000
MAKS_TEKS = 3_000_000
SUDAH_ADA = {"sherlock holmes", "max havelaar", "malay archipelago", "time machine", "alice", "the prophet"}
WARNA = ["#1f4e5f", "#0f7a6c", "#3c2a68", "#c9452b", "#5b6b2f"]


def gagal(s):
    sys.exit("DITOLAK: " + s)


def ambil(url, awal=None):
    r = urllib.request.Request(url, headers={"User-Agent": "RakBaca/1.0 (lkahpee.com)"})
    with urllib.request.urlopen(r, timeout=90) as f:
        return f.read(awal) if awal else f.read()


def periksa_data(d, katalog):
    for k in ("id", "judul", "penulis", "tahun", "bahasa", "ket", "sumber", "hak"):
        if not d.get(k):
            gagal(f"'{k}' kosong")
    if not re.fullmatch(r"[a-z0-9-]{3,50}", d["id"]):
        gagal("id hanya huruf kecil, angka, dan tanda hubung")
    if not d["sumber"].startswith("https://"):
        gagal("sumber harus tautan https")
    if len(d["ket"]) > 220:
        gagal("ket maksimal 220 huruf")
    for h in d["hak"]:
        if not (h.get("nama") and h.get("peran") and str(h.get("bukti", "")).startswith("https://")):
            gagal("setiap pencipta perlu nama, peran, dan tautan bukti tahun wafat")
        if h.get("dasar"):
            # Anonim/nama samaran: 50 tahun sejak terbit (UU 28/2014 Pasal 39 ayat 2 dan Pasal 60 ayat 3).
            # Peraturan perundang-undangan: tanpa hak cipta (Pasal 42). Di sini sengaja lebih ketat: 120 tahun.
            if h["dasar"] not in ("anonim", "peraturan") or "wafat" in h:
                gagal("dasar hanya 'anonim' atau 'peraturan', tanpa tahun wafat")
            if not isinstance(h.get("terbit"), int) or date.today().year - h["terbit"] <= 120:
                gagal("buku tanpa nama pencipta hanya boleh bila terbit lebih dari 120 tahun lalu")
            continue
        # UU 28/2014 Pasal 58: seumur hidup + 70 tahun, dihitung mulai 1 Januari tahun berikutnya.
        if not isinstance(h.get("wafat"), int) or date.today().year - h["wafat"] <= 70:
            gagal(f"hak cipta {h['nama']} belum pasti habis (wafat: {h.get('wafat')})")
    j = d["judul"].lower()
    if any(s in j for s in SUDAH_ADA) or any(b["id"] == d["id"] or b["judul"].lower() == j for b in katalog):
        gagal("buku ini sudah ada di rak")


def cek(katalog):
    ids = [b["id"] for b in katalog]
    if len(ids) != len(set(ids)):
        gagal("ada id ganda di katalog")
    for b in katalog:
        if b["jenis"] == "teks" and not (DIR / "teks" / (b["id"] + ".json")).is_file():
            gagal(f"berkas teks {b['id']} tidak ada")
        if b["jenis"] == "pdf" and not b["berkas"].startswith("https://archive.org/cors/"):
            gagal(f"alamat PDF {b['id']} salah")
    print(f"Katalog baik: {len(katalog)} buku")


def main():
    a = sys.argv[1:]
    katalog = json.loads(KATALOG.read_text("utf-8")) if KATALOG.exists() else []
    if a == ["cek"]:
        return cek(katalog)
    if len(a) not in (3, 4) or a[0] not in ("pdf", "teks"):
        sys.exit(__doc__)
    d = json.loads(Path(a[-1]).read_text("utf-8"))
    periksa_data(d, katalog)
    b = {k: d[k] for k in ("id", "judul", "penulis", "tahun", "bahasa", "ket", "sumber", "hak")}
    b |= {"jenis": a[0], "warna": WARNA[len(katalog) % 5], "tanggal": date.today().isoformat()}
    teks = None
    if a[0] == "pdf":
        meta = json.loads(ambil("https://archive.org/metadata/" + urllib.parse.quote(a[1])))
        f = next((f for f in meta.get("files", []) if f["name"] == a[2]), None)
        if not f or f.get("private") == "true":
            gagal("PDF itu tidak ada atau tidak terbuka di Internet Archive")
        if int(f["size"]) > MAKS_PDF:
            gagal(f"PDF {int(f['size'])/1e6:.0f} MB, terlalu besar untuk HP (maks 40)")
        b["berkas"] = f"https://archive.org/cors/{a[1]}/{urllib.parse.quote(a[2])}"
        b["mb"] = round(int(f["size"]) / 1048576, 1)
        if ambil(b["berkas"], 5) != b"%PDF-":
            gagal("berkas itu bukan PDF")
    else:
        teks = json.loads(Path(a[1]).read_text("utf-8"))
        if not (isinstance(teks, list) and teks and all(isinstance(c.get("t"), str) and c["t"].strip() and c.get("p") and all(isinstance(p, str) for p in c["p"]) for c in teks)):
            gagal("format teks salah atau ada bab kosong")
        isi = " ".join(p for c in teks for p in c["p"])
        if re.search(r"project gutenberg|gutenberg-tm", isi, re.I):
            gagal("teks lisensi Gutenberg masih ikut")
        if "[Illustration" in isi:
            gagal("tanda [Illustration] masih ikut")
        b["kata"], b["bab"] = len(isi.split()), len(teks)
        teks = json.dumps(teks, ensure_ascii=False, separators=(",", ":"))
        if b["kata"] < 2000 or len(teks.encode()) > MAKS_TEKS:
            gagal(f"panjang teks tidak wajar ({b['kata']} kata)")
        (DIR / "teks").mkdir(exist_ok=True)
        (DIR / "teks" / (b["id"] + ".json")).write_text(teks, "utf-8")
    katalog.insert(0, b)
    KATALOG.write_text(json.dumps(katalog, ensure_ascii=False, indent=1) + "\n", "utf-8")
    cek(katalog)


main()
