"""Assemble les neuf vidéos de lot, dans l'ordre du tableur, puis vérifie le tout."""
import subprocess, pathlib, os, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
sys.stdout.reconfigure(encoding="utf8")
NAMES = {int(p.stem[1]): p.name for p in (R / "videos").glob("L?_*.mp4")}
ids = [l.split() for l in (R / "briefs/ids.txt").read_text().splitlines()]


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True, check=True).stdout)


tot = 0
for n in map(int, sys.argv[1:]) if sys.argv[1:] else range(1, 10):  # ex. join.py 1
    t = R / "build/r" / f"titre{n}.mp4"
    subprocess.run([str(R / ".venv/Scripts/manimgx.exe"), "render", str(R / "clips/titles.py"), f"Lot{n}", "-o", str(t)],
                   check=True, capture_output=True, env={**os.environ, "PYTHONIOENCODING": "utf8"})
    fs = [t] + [R / "videos/clips" / f"{u}.mp4" for l, u in ids if l == f"L{n}"]
    lst = R / "build/r" / f"lot{n}.txt"
    lst.write_text("".join(f"file '{f.as_posix()}'\n" for f in fs), "utf8")
    out = R / "build/r" / NAMES[n]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-fps_mode", "cfr", "-r", "60", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", str(out)], check=True)
    err = subprocess.run(["ffmpeg", "-v", "error", "-i", str(out), "-f", "null", "-"], capture_output=True, text=True).stderr
    d, s = dur(out), sum(map(dur, fs))
    assert abs(d - s) < .3, (n, d, s)
    tot += d
    os.replace(out, R / "videos" / NAMES[n])
    print(f"{NAMES[n]}  {len(fs) - 1} clips  {d / 60:.1f} min  écart {d - s:+.2f} s  décodage {'ok' if not err else err[:200]}", flush=True)
have = {p.stem for p in (R / "videos/clips").glob("*.mp4")}
want = {u for _, u in ids}
print(f"total {tot / 60:.1f} min ; clips {len(have)}/{len(want)} ; manquants {sorted(want - have)} ; en trop {sorted(have - want)}")
