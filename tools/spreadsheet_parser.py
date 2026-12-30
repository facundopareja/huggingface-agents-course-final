from smolagents import Tool
from openpyxl import load_workbook

class SpreadsheetParserTool(Tool):
    name = "spreadsheet_parser"
    description = "Returns a description, line-by-line, of the spreadsheet's contents as a string"
    inputs = {
        "filename": {
            "type": "string",
            "description": "The name of the spreadsheet you want parsed.",
        },
    }
    output_type = "string"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def forward(self, filename: str) -> str:
        assert isinstance(filename, str), "Your filename must be a string"
        try:
            data_string = ""
            row_number = 1
            wb = load_workbook(f"files/{filename}")
            ws = wb.active
            for row_number, row in enumerate(ws.values, start=1):
                row_values = []
                for value in row:
                    row_values.append(str(value))
                data_string += f"Row {row_number} is {','.join(row_values)}\n"
            return data_string
        except RuntimeError:
            return "The file doesn't exist or it's not a valid spreadsheet file."