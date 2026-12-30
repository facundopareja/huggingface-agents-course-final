from smolagents import Tool

class FileParserTool(Tool):
    name = "file_parser"
    description = "Reads and return the specified's file contents as a string"
    inputs = {
        "filename": {
            "type": "string",
            "description": "The name of the file you want parsed.",
        },
    }
    output_type = "string"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def forward(self, filename: str) -> str:
        assert isinstance(filename, str), "Your filename must be a string"
        try:
            with open(f"files/{filename}","r") as f:
                return f.read()
        except RuntimeError:
            return "The file doesn't exist or it's not a valid image file."