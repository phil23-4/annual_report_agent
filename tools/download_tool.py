from pathlib import Path

import requests

from config.settings import OUTPUT_DIR
from tools.file_utils import ensure_dir, safe_company_name, guess_extension_from_url
from tools.language_detection import is_english_pdf


def download_annual_report(
    company_name: str,
    year: int,
    report_url: str,
    base_dir: str | Path = OUTPUT_DIR,
) -> str:
    """
    Download a single annual report PDF/HTML and save to local filesystem.

    - Enforces year between 2018 and 2025.
    - Normalizes company name for directory structure.
    - Guesses extension from URL (default .pdf).
    - If PDF, checks that the content is English; deletes file if not.

    Returns the local path as a string.
    """
    if year < 2018 or year > 2025:
        raise ValueError("Year must be between 2018 and 2025.")

    safe_company = safe_company_name(company_name)
    target_dir = ensure_dir(Path(base_dir) / safe_company / str(year))

    ext = guess_extension_from_url(report_url)
    filename = f"{safe_company}_{year}_annual_report{ext}"
    local_path = target_dir / filename

    resp = requests.get(report_url, timeout=30)
    resp.raise_for_status()
    local_path.write_bytes(resp.content)

    if ext == ".pdf" and not is_english_pdf(local_path):
        local_path.unlink(missing_ok=True)
        raise ValueError("Downloaded PDF is not English")

    return str(local_path)
