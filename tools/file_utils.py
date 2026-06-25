from pathlib import Path
import re


def ensure_dir(path: str | Path) -> Path:
    """
    Ensure directory exists and return it as a Path.
    """
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def safe_company_name(name: str) -> str:
    """
    Normalize company name for filesystem use.
    """
    name = name.strip().upper()
    name = re.sub(r"[^\w\-]+", "_", name)
    return name


def guess_extension_from_url(url: str) -> str:
    """
    Guess file extension from URL; default to .pdf.
    """
    url_lower = url.lower()
    for ext in [".pdf", ".html", ".htm"]:
        if ext in url_lower:
            return ext
    return ".pdf"
