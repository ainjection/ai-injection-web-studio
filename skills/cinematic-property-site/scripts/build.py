"""Inject FLY_LIST (which forward fly-through clips exist in media/fly) into index.html. Run after adding/removing clips."""
import re, pathlib
root = pathlib.Path(__file__).parent
clips = sorted(p.stem for p in (root / "media/fly2").glob("*.mp4"))
html = (root / "index.html").read_text(encoding="utf-8")
html = re.sub(r"const FLY = new Set\((?:FLY_LIST|\[[^\]]*\])\);", "const FLY = new Set(%s);" % repr(clips).replace("'", '"'), html)
(root / "index.html").write_text(html, encoding="utf-8")
print(len(clips), "fly clips:", ", ".join(clips))
assert f'"{clips[0]}"' in html if clips else True
