"""Re-cut reel_square.mp4 as a true 1080x1080 square (no pillarbox): the window y 196 to 1276 of
reel.mp4 holds the slug (from y 246) and the kit captions (to y 1234) with 40 px or more to spare."""
import subprocess, pathlib, os
d = pathlib.Path(__file__).resolve().parent.parent
src, dst = d / "reel.mp4", d / "reel_square.mp4"
tmp = d / "build" / "reel_square_true.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-vf", "crop=1080:1080:0:196,format=yuv420p",
                "-map", "0:v", "-map", "0:a?", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                "-c:a", "copy", "-movflags", "+faststart", str(tmp)], check=True)
os.replace(tmp, dst)
print(dst)
