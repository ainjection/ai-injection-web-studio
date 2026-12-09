"""Silent ping-pong room loops from short generated clips: forward + reverse concatenated, so the loop never jumps.
Usage: python make_loops.py <src_clip.mp4> <room> [out_dir=media]  ->  media/<room>.mp4 + media/<room>.jpg poster"""
import subprocess, sys, pathlib
src, room = sys.argv[1], sys.argv[2]; out = pathlib.Path(sys.argv[3] if len(sys.argv) > 3 else 'media'); out.mkdir(exist_ok=True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',src,'-filter_complex',
  '[0:v]scale=1280:720,setsar=1,split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1:a=0[v]','-map','[v]','-an',
  '-c:v','libx264','-crf','21','-preset','fast','-pix_fmt','yuv420p','-profile:v','high','-level:v','4.1','-movflags','+faststart',str(out/f'{room}.mp4')],check=True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',src,'-frames:v','1','-vf','scale=1280:720','-q:v','3',str(out/f'{room}.jpg')],check=True)
print(out/f'{room}.mp4')
