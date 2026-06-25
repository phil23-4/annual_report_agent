from functools import cached_property
from pathlib import Path

from google.genai import Client
from google.adk.agents import LlmAgent
from google.adk.models import Gemini
from google.adk.tools.google_search_tool import GoogleSearchTool
from google.adk.tools import url_context
from google.adk.tools.python_tool import PythonTool

from tools.download_tool import download_annual_report


class GlobalGemini(Gemini):
    """Gemini client pinned to a specific Vertex AI location."""

    @cached_property
    def api_client(self) -> Client:
        # Adjust location if needed for your Vertex AI setup
        return Client(vertexai=True, location="us-central1")


def load_instructions() -> str:
    path = Path(__file__).parent / "instructions.txt"
    return path.read_text(encoding="utf-8")


download_tool = PythonTool(
    name="download_annual_report",
    description=(
        "Download an annual report from a given URL and save it to the local filesystem. "
        "Use only after you are confident the URL is the correct English annual report "
        "for the requested company and year (2018–2025)."
    ),
    func=download_annual_report,
)

annual_report_agent = LlmAgent(
    name="English_Annual_Report_Downloader",
    model=GlobalGemini(model="gemini-3.5-flash"),
    description=(
        "Agent that locates and downloads English-language annual reports for companies "
        "for years 2018–2025, saving them to the local filesystem."
    ),
    instruction=load_instructions(),
    tools=[
        GoogleSearchTool(),
        url_context,
        download_tool,
    ],
)
