"""Download finished H3 fly-throughs (results.json: {edge: url}) to raw/ (KEEP these — they carry the audio), transcode to 720p WITH audio into media/fly, write QA strips to ../qa/fly-<edge>.jpg. NEVER add -an here."""
import json, subprocess, pathlib, sys
root = pathlib.Path(__file__).parent
res = json.loads((root / "results.json").read_text())
out = root / "media/fly"; out.mkdir(parents=True, exist_ok=True)
qa = root.parent / "qa"; raw = root / "raw"; raw.mkdir(exist_ok=True)
for edge, url in res.items():
    src = raw / f"{edge}.mp4"; dst = out / f"{edge}.mp4"
    if not src.exists():
        subprocess.run(["curl", "-s", "-o", str(src), url], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(src), "-vf", "scale=1280:720", "-c:v", "libx264", "-crf", "21", "-preset", "fast",
                    "-pix_fmt", "yuv420p", "-profile:v", "high", "-level:v", "4.1", "-movflags", "+faststart", "-c:a", "aac", "-b:a", "128k", str(dst)], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(dst), "-vf", "select='not(mod(n\\,40))',scale=400:-2,tile=6x1", "-vsync", "vfr", "-frames:v", "1", str(qa / f"fly-{edge}.jpg")], check=True)
    print(edge, dst.stat().st_size // 1024, "KB")
