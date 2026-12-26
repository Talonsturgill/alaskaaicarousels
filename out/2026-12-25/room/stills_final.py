"""Pull full-size frames of every shot from the final cut and its square, and index them with shas."""
import hashlib, json, subprocess, sys, os
R = os.path.dirname(os.path.abspath(__file__)) + '/render'
SHOTS = [('s1a', 0.0), ('s1a', 0.75), ('s1b', 2.0), ('s1b', 4.0), ('s1c', 9.0), ('s2a', 11.67), ('s2b', 15.0), ('s3a', 18.8),
         ('s3b', 21.0), ('s4a', 24.3), ('s5a', 27.7), ('s5b', 31.0), ('s5b', 33.6)]
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
for name, video in (('final', 'final.mp4'), ('final_square', 'final_square.mp4')):
    d = f'{R}/stills_{name}'; os.makedirs(d, exist_ok=True)
    frames = []
    for shot, t in SHOTS:
        out = f'{d}/{shot}_{t:05.2f}.png'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', f'{R}/{video}', '-frames:v', '1', out], check=True)
        frames.append({'shot': shot, 't_s': t, 'file': out, 'sha256': sha(out)})
    json.dump({'video': f'{R}/{video}', 'video_sha256': sha(f'{R}/{video}'), 'note': 'full-size frames, every shot', 'frames': frames},
              open(f'{d}/index.json', 'w'), indent=1)
    print(d, len(frames))
