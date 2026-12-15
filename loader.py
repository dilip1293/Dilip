"""Step 1 of the agent: READ your files and turn them into plain text pieces."""
from pathlib import Path


def read_file(path: Path) -> str:
    """Return the text inside one file, depending on its type."""
    ext = path.suffix.lower()
    if ext in {".txt", ".md", ".csv"}:
        return path.read_text(encoding="utf-8", errors="ignore")
    if ext == ".pdf":
        from pypdf import PdfReader
        return "\n".join(page.extract_text() or "" for page in PdfReader(path).pages)
    if ext == ".docx":
        from docx import Document
        return "\n".join(p.text for p in Document(path).paragraphs)
    if ext == ".xlsx":
        from openpyxl import load_workbook
        lines = []
        for sheet in load_workbook(path, read_only=True, data_only=True):
            for row in sheet.iter_rows(values_only=True):
                lines.append(", ".join("" if c is None else str(c) for c in row))
        return "\n".join(lines)
    return ""  # unsupported file type: skip it


def load_chunks(folder: str = "docs", size: int = 800):
    """Read every file in the folder and cut it into small pieces ("chunks").
    Returns a list of (filename, text) pairs."""
    chunks = []
    for path in sorted(Path(folder).rglob("*")):
        if not path.is_file():
            continue
        try:
            text = read_file(path)
        except Exception as e:
            print(f"Skipping {path.name}: {e}")
            continue
        for i in range(0, len(text), size):
            piece = text[i:i + size].strip()
            if piece:
                chunks.append((path.name, piece))
    return chunks
