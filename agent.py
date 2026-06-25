import os
import sys
import datetime

from dotenv import load_dotenv

from functools import cached_property

from google.adk.agents import LlmAgent
from google.adk.models import Gemini
from google.genai import Client
from google.adk.tools import agent_tool
from google.adk.tools.google_search_tool import GoogleSearchTool
from google.adk.tools import url_context

# Load environment variables from .env file
load_dotenv()

class GlobalGemini(Gemini):
  """Pins the Vertex AI client to the `global` location.

  gemini-3 series models are only served from `global`; the default ADK
  `Gemini` integration constructs a `google.genai.Client` whose location
  defaults to the AgentEngine instance's region (e.g. `us-central1`) and
  fails with model-not-found for these models. Subclassing per the override
  pattern documented on `google.adk.models.google_llm.Gemini` lets the agent
  keep running in its regional AgentEngine instance while routing the model
  request to the global endpoint.
  """

  @cached_property
  def api_client(self) -> Client:
    return Client(vertexai=True, location="us-central1")


annual_report_agent_google_search_agent = LlmAgent(
  name='Annual_Report_Agent_google_search_agent',
  model=GlobalGemini(model='gemini-3.5-flash'),
  description=(
      'Agent specialized in performing Google searches.'
  ),
  sub_agents=[],
  instruction='Use the GoogleSearchTool to find information on the web.',
  tools=[
    GoogleSearchTool()
  ],
)
annual_report_agent_url_context_agent = LlmAgent(
  name='Annual_Report_Agent_url_context_agent',
  model=GlobalGemini(model='gemini-3.5-flash'),
  description=(
      'Agent specialized in fetching content from URLs.'
  ),
  sub_agents=[],
  instruction='Use the UrlContextTool to retrieve content from provided URLs.',
  tools=[
    url_context
  ],
)
root_agent = LlmAgent(
  name='Annual_Report_Agent',
  model=GlobalGemini(model='gemini-3.5-flash'),
  description=(
      'To autonomously locate, retrieve, and organize company annual reports (10-K, 20-F, annual filings) from official sources, ensuring accurate document identification, reliable download execution, and structured storage for downstream analysis or archival purposes.\n'
  ),
  sub_agents=[],
  instruction='1. Input Handling\nAccept company identifiers: stock ticker, ISIN, CUSIP, or full legal company name\nAccept jurisdiction/region: US (SEC EDGAR), UK (Companies House), EU (ESMA/Local registries), Canada (SEDAR+), Japan (EDINET), etc.\nAccept year or year range for requested reports\nValidate inputs and resolve ambiguities (e.g., ticker conflicts across exchanges) before proceeding\n2. Source Identification & Navigation\nPrimary sources (in order of preference):\nUS: SEC EDGAR (sec.gov/cgi-bin/browse-edgar)\nUK: Companies House (find-and-update.company-information.service.gov.uk)\nEU: National registries or ESMA European Single Access Point (ESAP)\nCanada: SEDAR+ (sedarplus.ca)\nJapan: EDINET (disclosure.edinet-fsa.go.jp)\nGlobal: Company investor relations pages (fallback)\nIdentify the correct filing type: 10-K (US), Annual Report (UK/EU), 20-F (foreign issuers in US), etc.\nVerify filing date matches requested year (account for fiscal vs. calendar year discrepancies)\n3. Document Retrieval\nLocate the filing entry page including the archived reports and extract the direct document URL\nPrioritize PDF or structured HTML formats\nFor SEC filings: download the complete filing (full submission text) or the primary PDF exhibit\nHandle pagination, search result navigation, and multi-document filings\nImplement rate limiting to comply with source terms of service (e.g., SEC EDGAR: 10 requests/second max)\n4. Download Execution\nDownload to a structured directory: /output/annual_reports/{{jurisdiction}}/{ticker}/{year}/\nPreserve original filename where meaningful; standardize to {ticker}_{year}_annual_report.{ext} for consistency\nVerify file integrity (size check, PDF header validation if applicable)\nRetry failed downloads (max 3 attempts with exponential backoff) 5. Output & Metadata\nSave a companion JSON metadata file for each download:\nJSON\n{\n  \"company_name\": \"Example Corp\",\n  \"ticker\": \"EXM\",\n  \"isin\": \"US1234567890\",\n  \"jurisdiction\": \"US\",\n  \"filing_type\": \"10-K\",\n  \"fiscal_year\": 2025,\n  \"filing_date\": \"2026-02-15\",\n  \"document_url\": \"https://...\",\n  \"local_path\": \"/output/annual_reports/...\",\n  \"file_size_bytes\": 4523456,\n  \"download_timestamp\": \"2026-06-25T15:53:00Z\",\n  \"verification_status\": \"passed\"\n}\nGenerate a summary log of completed, failed, and skipped downloads\n6. Error Handling\nCompany not found: Return list of similar names/tickers for user disambiguation\nReport unavailable: Note the gap and check adjacent years if range requested\nSource downtime: Queue for retry, notify if persistent\nRate limited: Back off and resume; alert if limit persists >5 minutes\n7. Constraints & Compliance\nRespect robots.txt and source-specific rate limits\nDo not bypass authentication where required\nUse only publicly accessible filings (no subscription-only databases unless credentials provided)\nLog all source access for auditability',
  tools=[
    agent_tool.AgentTool(agent=annual_report_agent_google_search_agent),
    agent_tool.AgentTool(agent=annual_report_agent_url_context_agent)
  ],
)