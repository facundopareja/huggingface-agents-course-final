import yt_dlp
import whisper
from smolagents import Tool

class YoutubeVideoTranscriberTool(Tool):
    name = "video_transcriber"
    description = "Provides a transcription of a youtube video."
    inputs = {
        "youtube_url": {
            "type": "string",
            "description": "The url of the video you want transcribed.",
        },
    }
    output_type = "string"

    def __init__(self, size="small", **kwargs):
        super().__init__(**kwargs)
        self.model = whisper.load_model(size)

    def forward(self, youtube_url: str) -> str:
        assert isinstance(youtube_url, str), "Your filename must be a string"
        try:
            ydl_opts = {
                "format": "bestaudio/best",
                "outtmpl": "downloads/%(title)s.%(ext)s",
                "postprocessors": [{
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                }],
            }
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(youtube_url, download=True)
                title = info["title"]
                transcribed_text = self.model.transcribe(f"downloads/{title}.mp3")["text"]
                return f"This is the transcribed video: {transcribed_text}"
        except RuntimeError:
            return "The file doesn't exist or it's not a valid audio file."