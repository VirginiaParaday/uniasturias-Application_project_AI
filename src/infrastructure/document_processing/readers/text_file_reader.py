from pathlib import Path


class TextFileReader:
    """
    Lee archivos de texto.
    """

    def read(self, file_path: Path) -> str:
        return file_path.read_text(encoding="utf-8")