import io
from pathlib import Path
from typing import BinaryIO
import fitz
from docx import Document


class ResumeService:
    SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt"}

    def __init__(self, max_upload_mb: int = 5):
        self.max_upload_mb = max_upload_mb

    def validate_file(self, filename: str, size_bytes: int) -> tuple[bool, str]:
        extension = Path(filename).suffix.lower()
        if extension not in self.SUPPORTED_EXTENSIONS:
            return False, "Unsupported file format. Upload a PDF, DOCX, or TXT file."
        if size_bytes <= 0:
            return False, "The uploaded file is empty."
        if size_bytes > self.max_upload_mb * 1024 * 1024:
            return False, f"The resume exceeds the {self.max_upload_mb} MB upload limit."
        return True, ""

    def extract_text(self, uploaded_file: BinaryIO, filename: str) -> str:
        extension = Path(filename).suffix.lower()
        data = uploaded_file.getvalue()
        if not data:
            raise ValueError("The uploaded resume is empty.")
        if extension == ".pdf":
            return self.extract_pdf(data)
        if extension == ".docx":
            return self.extract_docx(data)
        if extension == ".txt":
            return self.extract_txt(data)
        raise ValueError("Unsupported resume format.")

    def extract_pdf(self, data: bytes) -> str:
        try:
            with fitz.open(stream=data, filetype="pdf") as document:
                text = "\n".join(page.get_text("text") for page in document)
        except Exception as exc:
            raise ValueError("The PDF could not be read. It may be corrupted or password protected.") from exc
        return self.clean_text(text)

    def extract_docx(self, data: bytes) -> str:
        try:
            document = Document(io.BytesIO(data))
            parts = [p.text for p in document.paragraphs]
            for table in document.tables:
                for row in table.rows:
                    parts.append(" | ".join(cell.text for cell in row.cells))
        except Exception as exc:
            raise ValueError("The DOCX could not be read. It may be corrupted.") from exc
        return self.clean_text("\n".join(parts))

    def extract_txt(self, data: bytes) -> str:
        for encoding in ("utf-8", "utf-8-sig", "cp1252"):
            try:
                return self.clean_text(data.decode(encoding))
            except UnicodeDecodeError:
                continue
        raise ValueError("The TXT file could not be decoded.")

    def clean_text(self, text: str) -> str:
        lines = [" ".join(line.split()) for line in text.splitlines()]
        cleaned = "\n".join(line for line in lines if line)
        if len(cleaned) < 20:
            raise ValueError("No readable resume content was found.")
        return cleaned[:12000]
