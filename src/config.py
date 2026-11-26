"""
Configuration and constants for the donor analytics assistant.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env if present (for local development)
load_dotenv()

# Paths
PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data"
KNOWLEDGE_DIR = PROJECT_ROOT / "knowledge"
DB_PATH = DATA_DIR / "donors.db"

# API configuration
try:
    import streamlit as st
    ANTHROPIC_API_KEY = st.secrets.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_API_KEY")
    OPENAI_API_KEY = st.secrets.get("OPENAI_API_KEY") or os.environ.get("OPENAI_API_KEY")
except Exception:
    ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY")
    OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

# Model configuration
DEFAULT_MODEL = "gpt-5.4-mini"
AVAILABLE_MODELS = {
    "gpt-5.4-mini": "GPT-5.4 mini (fast, cheap)",
    "gpt-5.4": "GPT-5.4 (capable, moderate cost)",
    "claude-sonnet-4-6": "Claude Sonnet",
    "claude-haiku-4-5": "Claude Haiku (faster, cheaper)",
}

# Tool use limits
MAX_TOOL_CALLS_PER_TURN = 5  # prevent infinite loops
MAX_RESULTS_PER_QUERY = 20   # default limit for search results

# Organization configuration. Set ORG_NAME in the environment (or .env) so the
# UI and prompts name your organization; describe it in knowledge/org_context.md.
ORG_NAME = os.environ.get("ORG_NAME", "Your Organization")
# State where the organization is based; the mock data generator clusters
# donors there, as real donor bases tend to be concentrated near home.
HOME_STATE = os.environ.get("HOME_STATE", "OH")

# UI configuration
APP_TITLE = "Donor Analytics Assistant"
APP_SUBTITLE = f"Ask questions about {ORG_NAME}'s donor database in plain English"
