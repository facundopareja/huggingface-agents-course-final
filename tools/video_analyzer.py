import re
import whisper
from smolagents import Tool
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

def download_youtube_video(url):
    with tempfile.TemporaryDirectory() as tmp:
        for name, fmt in [("video", "bv"), ("audio", "ba")]:
            opts = {
                "format": fmt,
                "outtmpl": f"{tmp}/{name}.%(ext)s",
                "noplaylist": True,
            }
            with yt_dlp.YoutubeDL(opts) as ydl:
                ydl.download([url])

class VideoAnalyzerTool(Tool):
    name = "video_analyzer"
    description = "Returns both images and a transcript of the video received by parameter."
    inputs = {
        "target": {
            "type": "string",
            "description": "The name of the file you want parsed. It also accepts Youtube links",
        },
    }
    output_type = "string"

    def __init__(self, size="small", **kwargs):
        super().__init__(**kwargs)
        self.pending = []
        self.model = whisper.load_model(size)

    def forward(self, target: str) -> str:
        assert isinstance(target, str), "Your target must be a string"
        try:
            if re.match("https://www.youtube", target):
                    with tempfile.TemporaryDirectory() as tmp:
                        for name, fmt in [("video", "bv[ext=mp4]"), ("audio", "ba[ext=m4a]")]:
                            opts = {
                                "format": fmt,
                                "outtmpl": f"{tmp}/{name}.%(ext)s",
                                "noplaylist": True,
                            }
                            with yt_dlp.YoutubeDL(opts) as ydl:
                                ydl.download([target])
                        self.pending = video_to_frames(cap=cv2.VideoCapture(f"{tmp}/video.mp4"))
                        transcribed_text = self.model.transcribe(f"{tmp}/audio.m4a")["text"]

            else:
                path = f"files/{target}"
                self.pending = video_to_frames(cap=cv2.VideoCapture(path))
                transcribed_text = self.model.transcribe(path)["text"]
            return f"This is the transcribed text: {transcribed_text}"
        except RuntimeError:
            return "The file doesn't exist or it's not a valid image/video file."