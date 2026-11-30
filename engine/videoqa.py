"""Two-pass QA on the RENDERED video (not previews).
Pass 1: contact sheets of one frame every second (look at every one).
Pass 2: automatic checks: frozen stretches (no visual change for > 1.5 s), sudden jumps inside a shot,
duration 90-105 s, size 1080x1920, audio present.
Usage: python3 videoqa.py video.mp4 outdir [cut_times_comma_separated]"""
import sys, os, subprocess, json
import numpy as np
from PIL import Image

def probe(v):
    r = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height", "-of", "json", v]))
    return r

def frames(v, fps, scale):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", v, "-vf", f"fps={fps},scale={scale[0]}:{scale[1]}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    n = scale[0] * scale[1] * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield np.frombuffer(b, np.uint8).reshape(scale[1], scale[0], 3)

def run(v, out, cuts=()):
    os.makedirs(out, exist_ok=True)
    info = probe(v); dur = float(info["format"]["duration"])
    vs = [s for s in info["streams"] if s["codec_type"] == "video"][0]
    report = {"duration": dur, "size": f'{vs["width"]}x{vs["height"]}', "audio": any(s["codec_type"] == "audio" for s in info["streams"]), "issues": []}
    if not (90 <= dur <= 105.5): report["issues"].append(f"duration {dur:.1f}s outside 90-105")
    if (vs["width"], vs["height"]) != (1080, 1920): report["issues"].append("size is not 1080x1920")
    # pass 1: contact sheets, 1 fps
    thumbs = [Image.fromarray(f) for f in frames(v, 1, (216, 384))]
    for s in range(0, len(thumbs), 24):
        sheet = Image.new("RGB", (216 * 8, 384 * 3), "black")
        for k, im in enumerate(thumbs[s:s + 24]): sheet.paste(im, ((k % 8) * 216, (k // 8) * 384))
        sheet.save(os.path.join(out, f"sheet_{s // 24 + 1}.jpg"), quality=80)
    # pass 2: motion analysis at 10 fps, small frames
    prev = None; still = 0.0; diffs = []
    for i, f in enumerate(frames(v, 10, (108, 192))):
        g = f.astype(np.int16)
        if prev is not None:
            dmean = float(np.abs(g - prev).mean()); diffs.append((i / 10, dmean))
            still = still + 0.1 if dmean < 0.35 else 0.0
            if abs(still - 1.6) < 0.05: report["issues"].append(f"frozen picture around {i / 10 - 1.5:.1f}s")
        prev = g
    near_cut = lambda t: any(abs(t - c) < 0.25 for c in cuts)
    for t, dm in diffs:
        if dm > 28 and not near_cut(t): report["issues"].append(f"sudden jump at {t:.1f}s (diff {dm:.0f})")
    json.dump(report, open(os.path.join(out, "qa.json"), "w"), indent=1)
    return report

if __name__ == "__main__":
    cuts = [float(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else []
    print(json.dumps(run(sys.argv[1], sys.argv[2], cuts), indent=1))
