"""Restore/attach audio for the walkthrough site. Run from the site version folder (e.g. v3/).
- raw/<edge>.mp4         : ORIGINAL Higgsfield downloads (keep audio! never -an these)
- media/fly2/<edge>.mp4  : 720p fly clips, both directions (silent)
- media/<room>.mp4       : silent ping-pong room loops
Outputs: media/aud/<edge>.m4a (loudnorm), media/fly3/<edge>.mp4 (video+audio), media/loops/<room>.mp4 (loop + arrival-edge audio).
Edit ROOM_AUD: room -> the edge whose audio should play while you stand in that room (usually the flight that arrives there)."""
import subprocess, pathlib, sys, json
root = pathlib.Path('.'); raw = root/'raw'; aud = root/'media/aud'; aud.mkdir(parents=True, exist_ok=True)
ROOM_AUD = json.loads(pathlib.Path('room_audio.json').read_text()) if pathlib.Path('room_audio.json').exists() else {}
def run(a): subprocess.run(a, check=True)
raws = [p.stem for p in raw.glob('*.mp4')]
for e in raws:
    dst = aud/f'{e}.m4a'
    if not dst.exists():
        run(['ffmpeg','-loglevel','error','-y','-i',str(raw/f'{e}.mp4'),'-vn','-af','loudnorm=I=-18:TP=-2:LRA=9','-c:a','aac','-b:a','128k',str(dst)])
fly2 = root/'media/fly2'; out = root/'media/fly3'; out.mkdir(exist_ok=True); missing = []
for p in sorted(fly2.glob('*.mp4')):
    e = p.stem; a, b = e.split('-'); src = e if e in raws else (f'{b}-{a}' if f'{b}-{a}' in raws else None)
    if not src: missing.append(e); continue
    run(['ffmpeg','-loglevel','error','-y','-i',str(p),'-i',str(aud/f'{src}.m4a'),'-map','0:v','-map','1:a','-c','copy','-shortest','-movflags','+faststart',str(out/p.name)])
print('fly clips without a raw audio source (fix by hand):', missing)
lo = root/'media/loops'; lo.mkdir(exist_ok=True)
for room, src in ROOM_AUD.items():
    v = root/f'media/{room}.mp4'
    dur = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(v)]))
    run(['ffmpeg','-loglevel','error','-y','-i',str(v),'-stream_loop','-1','-i',str(aud/f'{src}.m4a'),'-map','0:v','-map','1:a','-c:v','copy',
         '-af',f'afade=t=in:d=0.6,afade=t=out:st={dur-0.8}:d=0.8','-t',f'{dur:.3f}','-c:a','aac','-b:a','128k','-movflags','+faststart',str(lo/f'{room}.mp4')])
bad = [str(p) for p in list(out.glob('*.mp4'))+list(lo.glob('*.mp4')) if b'aac' not in subprocess.check_output(['ffprobe','-v','error','-select_streams','a','-show_entries','stream=codec_name','-of','csv=p=0',str(p)])]
print('outputs WITHOUT audio:', bad or 'none', '| fly3:', len(list(out.glob('*.mp4'))), 'loops:', len(list(lo.glob('*.mp4'))))
