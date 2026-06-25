from concurrent.futures import ProcessPoolExecutor, as_completed

from tqdm import tqdm
from google.adk.runners import run_agent

from agents.annual_report_agent import annual_report_agent
from batch.company_loader import load_companies
from batch.logging_utils import init_log, append_log
from config.settings import COMPANY_CSV_PATH, YEAR_RANGE, MAX_RETRIES, WORKERS


def process_company(row: dict, retries: int = MAX_RETRIES) -> dict:
    """
    Run the annual_report_agent for a single company with retry logic.
    Returns a dict suitable for logging.
    """
    company = row["company"]
    ticker = row.get("ticker", "")

    user_message = (
        f"Download English annual reports for {company}"
        f"{f' ({ticker})' if ticker else ''} "
        f"for {YEAR_RANGE} and save them locally."
    )

    last_error: str | None = None

    for _attempt in range(1, retries + 1):
        try:
            session = run_agent(annual_report_agent, user_message=user_message)
            return {
                "company": company,
                "ticker": ticker,
                "status": "success",
                "output": str(session.output),
                "error": "",
            }
        except Exception as e:  # noqa: BLE001
            last_error = str(e)

    return {
        "company": company,
        "ticker": ticker,
        "status": "failed",
        "output": "",
        "error": last_error or "Unknown error",
    }


def run_batch():
    """
    Run the batch process over all companies in the CSV with parallel workers,
    logging results to a CSV file and showing a tqdm progress bar.
    """
    init_log()
    rows = list(load_companies(COMPANY_CSV_PATH))

    with ProcessPoolExecutor(max_workers=WORKERS) as executor:
        futures = {executor.submit(process_company, row): row for row in rows}

        for future in tqdm(
            as_completed(futures),
            total=len(futures),
            desc="Processing companies",
        ):
            result = future.result()
            append_log(result)
