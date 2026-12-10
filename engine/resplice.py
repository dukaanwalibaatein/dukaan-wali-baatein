"""Re-render one time range of an episode and splice it into the existing video_bed.mp4 (audio kept from the original).
usage: python3 engine/resplice.py episodes/epNN/story2.py START END
START/END should be shot cut times so the splice is invisible."""
import sys, os, subprocess, importlib.util
story, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
here = os.path.dirname(os.path.abspath(story)); out = os.path.join(here, "render2")
sp = importlib.util.spec_from_file_location("S", story); S = importlib.util.module_from_spec(sp); sys.argv = [story]; sp.loader.exec_module(S)
D = S.D; FPS, W, H = D.FPS, D.W, D.H
src = os.path.join(out, "video_bed.mp4"); total = S.TOTAL
k0, k1 = round(a * FPS), min(round(b * FPS), int(total * FPS))
enc = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-an"]
seg = os.path.join(out, "seg.mp4")
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + enc + [seg], stdin=subprocess.PIPE)
for k in range(k0, k1): p.stdin.write(S.frame(k / FPS).convert("RGB").tobytes())
p.stdin.close(); p.wait()
parts = []
if k0 > 0:
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-t", f"{k0 / FPS:.4f}"] + enc + [os.path.join(out, "pa.mp4")], check=True); parts.append("pa.mp4")
parts.append("seg.mp4")
if k1 < int(total * FPS):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{k1 / FPS:.4f}", "-i", src] + enc + [os.path.join(out, "pb.mp4")], check=True); parts.append("pb.mp4")
open(os.path.join(out, "list.txt"), "w").write("".join(f"file '{x}'\n" for x in parts))
tmp = os.path.join(out, "spliced.mp4")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(out, "list.txt"), "-i", src,
                "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", tmp], check=True)
os.replace(tmp, src); print("spliced", a, b)
