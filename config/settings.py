from pathlib import Path

# Year range for the agent (inclusive, as a string for prompt convenience)
YEAR_RANGE = "2018-2025"

# Batch execution settings
MAX_RETRIES = 3
WORKERS = 4

# Paths
BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = BASE_DIR / "output" / "annual_reports"
COMPANY_CSV_PATH = BASE_DIR / "data" / "companies.csv"
LOG_PATH = BASE_DIR / "data" / "logs" / "batch_log.csv"
