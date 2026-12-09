"""python clips/make.py L2 [UC-BRI-01 …]  : rend, contrôle, planche-contact.  --final : 1080p60 vers videos/clips."""
import sys, re, os, subprocess, pathlib, concurrent.futures as cf
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.stdout.reconfigure(encoding="utf8")
final = "--final" in sys.argv
args = [a for a in sys.argv[1:] if a != "--final"]
f = ROOT / "clips" / f"{args[0].lower()}.py"
ids = args[1:] or [x.replace("_", "-") for x in re.findall(r"^class (UC_\w+)\(", f.read_text("utf8"), re.M)]


def one(uc):
    out = ROOT / "build/r" / f"{uc}.mp4"
    q = [] if final else ["-r", "960x540", "--fps", "20", "--preset", "ultrafast"]
    p = subprocess.run([str(ROOT / ".venv/Scripts/manimgx.exe"), "render", str(f), uc.replace("-", "_"), "-o", str(out), *q],
                       capture_output=True, env={**os.environ, "PYTHONIOENCODING": "utf8"})
    log = (p.stdout + p.stderr).decode("utf8", "replace")
    if p.returncode:
        return uc, "ÉCHEC\n" + "\n".join(log.strip().splitlines()[-8:])
    if final:
        os.replace(out, ROOT / "videos/clips" / f"{uc}.mp4")
    else:
        dur = float(re.search(r"([\d.]+) s,", log)[1])
        n = 15
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-vf",
                        f"fps={n / max(dur, 1):.4f},scale=480:-1,pad=486:276:3:3:gray,tile=3x5", "-frames:v", "1",
                        str(ROOT / "build/r" / f"{uc}.png")])
    d = re.search(r"([\d.]+) s,", log)
    lay = log[log.index("layout:"):].strip() if "layout:" in log else ""
    return uc, f"ok {d[1] if d else '?'} s  {lay}"


with cf.ThreadPoolExecutor(2) as ex:
    bad = 0
    for uc, r in ex.map(one, ids):
        bad += r.startswith("ÉCHEC")
        print(uc, r, flush=True)
print(f"{len(ids)} clips, {bad} échecs")
