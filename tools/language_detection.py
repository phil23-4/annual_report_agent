from pathlib import Path

from langdetect import detect
from PyPDF2 import PdfReader


def is_english_pdf(path: str | Path) -> bool:
    """
    Heuristic English detection: sample first few pages and run langdetect.
    Returns False on any error or if not a PDF.
    """
    try:
        p = Path(path)
        if not p.exists() or p.suffix.lower() != ".pdf":
            return False

        reader = PdfReader(str(p))
        text = ""
        for page in reader.pages[:3]:
            text += page.extract_text() or ""

        if not text.strip():
            return False

        lang = detect(text)
        return lang == "en"
    except Exception:
        return False
