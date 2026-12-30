import tempfile
import yt_dlp
import cv2
from PIL import Image

def video_to_frames(cap, n=8):
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    frames = []
    for i in range(n):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int((i + 0.5) * total / n))
        ok, f = cap.read()
        if ok:
            frames.append(Image.fromarray(f[..., ::-1].copy()))
    cap.release()
    return frames

def youtube_to_frames(url, n=8):
    with tempfile.TemporaryDirectory() as d:
        path = f"{d}/video.mp4"
        with yt_dlp.YoutubeDL({"format": "bv[height<=360][vcodec^=avc1]/b[height<=360]", "outtmpl": path, "quiet": True}) as ydl:
            ydl.download([url])
        cap = cv2.VideoCapture(path)
    return video_to_frames(cap)