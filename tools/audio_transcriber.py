import whisper
from smolagents import Tool

class AudioTranscriberTool(Tool):
    name = "audio_transcriber"
    description = "Provides a transcription of an audio file designed by the specified filename."
    inputs = {
        "filename": {
            "type": "string",
            "description": "The name of the file you want transcribed.",
        },
    }
    output_type = "string"

    def __init__(self, size="small", **kwargs):
        super().__init__(**kwargs)
        self.model = whisper.load_model(size)

    def forward(self, filename: str) -> str:
        assert isinstance(filename, str), "Your filename must be a string"
        try:
            transcribed_text = self.model.transcribe(f"files/{filename}")["text"]
            return f"This is the transcribed text: {transcribed_text}"
        except RuntimeError:
            return "The file doesn't exist or it's not a valid audio file."