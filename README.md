# Annual Report Downloader (Google ADK + Gemini)

This project is a multi-agent style pipeline that uses **Google ADK** and **Gemini**
to automatically locate and download **English-language annual reports** (or 10-K/20-F equivalents)
for companies between **2018–2025**, saving them to the local filesystem.

It supports:

- CSV-driven batch input of companies
- Parallel execution (Mac-friendly) using `ProcessPoolExecutor`
- Retry logic per company
- CSV logging of successes and failures
- English-language detection for PDFs
- Basic ticker → jurisdiction inference

---

## Project structure

```text
annual-report-downloader/
│
├── agents/
│   ├── __init__.py
│   ├── annual_report_agent.py
│   ├── instructions.txt
│   └── jurisdiction.py
│
├── tools/
│   ├── __init__.py
│   ├── download_tool.py
│   ├── language_detection.py
│   └── file_utils.py
│
├── batch/
│   ├── __init__.py
│   ├── batch_runner.py
│   ├── logging_utils.py
│   └── company_loader.py
│
├── config/
│   └── settings.py
│
├── data/
│   ├── companies.csv        # Input list of companies (you create this)
│   └── logs/
│       └── batch_log.csv    # Output log (auto-created)
│
├── output/
│   └── annual_reports/      # Downloaded reports (auto-created)
│
├── main.py
└── README.md
