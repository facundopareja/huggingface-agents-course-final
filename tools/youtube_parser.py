from smolagents import Tool
from tools.utils import youtube_to_frames

class YoutubeParser(Tool):
    name = "youtube_parser"
    description = "Returns images sampled from the Youtube video passed as parameter"
    inputs = {
        "youtube_url": {
            "type": "string",
            "description": "The name of the file you want parsed.",
        },
    }
    output_type = "array"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.pending = []

    def forward(self, youtube_url: str) -> str:
        assert isinstance(youtube_url, str), "Your URL must be a string"
        try:
            self.pending = youtube_to_frames(youtube_url)
            return
        except RuntimeError:
            return "The URL is not valid."