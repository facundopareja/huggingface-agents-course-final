from PIL import Image
from smolagents import Tool

class ImageParserTool(Tool):
    name = "image_parser"
    description = "Reads and returns images from the specified filename"
    inputs = {
        "filename": {
            "type": "string",
            "description": "The name of the file you want parsed.",
        },
    }
    output_type = "image"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def forward(self, filename: str) -> str:
        assert isinstance(filename, str), "Your filename must be a string"
        try:
            return Image.open(f"files/{filename}").convert("RGB")
        except RuntimeError:
            return "The file doesn't exist or it's not a valid image file."