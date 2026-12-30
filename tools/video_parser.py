import cv2
from pathlib import Path
from PIL import Image
from tools.utils import video_to_frames
from smolagents import Tool

VIDEO_EXTENSIONS = [".mp4", ".mov", ".avi", ".mkv", ".webm", ".flv", ".wmv",".mpeg"]

class VideoImageParser(Tool):
    name = "video_image_parser"
    description = "Reads and returns image/video as an array of images. Will accept filenames and youtube links"
    inputs = {
        "filename": {
            "type": "string",
            "description": "The name of the file you want parsed.",
        },
    }
    output_type = "array"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.pending = []

    def forward(self, filename: str) -> str:
        assert isinstance(filename, str), "Your filename must be a string"
        try:
            ext = Path(filename).suffix.lower()
            if ext in VIDEO_EXTENSIONS:
                self.pending = video_to_frames(cap=cv2.VideoCapture(f"files/{filename}"))
                return
            else:
                img = Image.open(f"files/{filename}").convert("RGB")
                self.pending.append(img.copy())
                return 
        except RuntimeError:
            return "The file doesn't exist or it's not a valid image/video file."