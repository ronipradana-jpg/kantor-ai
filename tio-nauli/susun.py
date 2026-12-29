#!/usr/bin/env python3
"""Susun episode Tio & Nauli dari klip, narasi, dan musik.

Pakai: python3 tio-nauli/susun.py <spec.json> <hasil.mp4>
Spec (lihat episode/ep01.json): path relatif terhadap folder spec.
  klip     : [{"file","dari","sampai","pelan"(opsional, 1.4 = lebih lambat 1.4x)}]
  narasi   : mp3 suara narator, dimulai di detik 0
  musik    : mp3 musik
  teks     : [[mulai, selesai, "teks, pakai \\n untuk baris baru"]]
Durasi hasil = jumlah durasi klip. Hasil 1080x1920, h264+aac, di bawah 9,5 MB.
"""
import json, subprocess, sys, tempfile
from pathlib import Path

spec_path, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
spec, base = json.loads(spec_path.read_text()), spec_path.parent
here = Path(__file__).resolve().parent
tmp = Path(tempfile.mkdtemp())

def t(s):
    return f"0:{int(s // 60):02d}:{s % 60:05.2f}"

ass = """[Script Info]
PlayResX: 720
PlayResY: 1280
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: K,FredokaKids,58,&H00FFFFFF,&H00FFFFFF,&H00663A12,&H00000000,0,0,0,0,100,100,0,0,1,6,0,8,60,60,118,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
for a, b, x in spec["teks"]:
    x = x.replace("\n", "\\N")
    ass += f"Dialogue: 0,{t(a)},{t(b)},K,,0,0,0,,{{\\fscx80\\fscy80\\t(0,140,\\fscx100\\fscy100)}}{x}\n"
(tmp / "c.ass").write_text(ass)

klip, cmd, fc, total = spec["klip"], ["ffmpeg", "-v", "error", "-y"], "", 0.0
for i, k in enumerate(klip):
    cmd += ["-i", str(base / k["file"])]
    p = k.get("pelan", 1)
    fc += (f"[{i}:v]trim={k['dari']}:{k['sampai']},setpts=(PTS-STARTPTS)*{p},fps=24,"
           f"scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1[v{i}];")
    total += (k["sampai"] - k["dari"]) * p
n = len(klip)
cmd += ["-i", str(base / spec["narasi"]), "-stream_loop", "-1", "-i", str(base / spec["musik"])]
fc += "".join(f"[v{i}]" for i in range(n))
fc += (f"concat=n={n}:v=1,ass={tmp}/c.ass:fontsdir={here}/bahan,fade=out:st={total-0.3:.2f}:d=0.3[v];"
       f"[{n}:a]loudnorm=I=-16:TP=-1.5,aresample=44100,aformat=channel_layouts=stereo,apad,asplit[n1][n2];"
       f"[{n+1}:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.35[m];"
       "[m][n2]sidechaincompress=threshold=0.04:ratio=5:attack=20:release=350[md];"
       "[n1][md]amix=inputs=2:duration=shortest:normalize=0,alimiter=limit=0.9,"
       f"afade=out:st={total-0.7:.2f}:d=0.7[a]")
kbps = min(3000, int(9.2 * 8000 / total) - 170)  # jaga ukuran di bawah 9,5 MB
cmd += ["-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", f"{total:.2f}", "-c:v", "libx264",
        "-b:v", f"{kbps}k", "-maxrate", f"{int(kbps*1.2)}k", "-bufsize", f"{kbps*2}k", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(out)]
subprocess.run(cmd, check=True)
mb = out.stat().st_size / 1e6
print(f"{out.name}: {total:.1f} dtk, {mb:.1f} MB")
if mb > 9.5:
    sys.exit("Terlalu besar untuk Chrome (batas 9,5 MB)")
