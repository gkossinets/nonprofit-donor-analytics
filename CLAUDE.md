# Nonprofit Donor Analytics

## Project overview

A working prototype of an AI-powered donor analytics assistant for a small nonprofit. It is meant to be a reusable template: an organization forks it, describes itself in `knowledge/org_context.md`, sets `ORG_NAME` (and `HOME_STATE`), and points it at mock data or its own schema. The code is deliberately simple so that others can read, understand, and modify it.

The bundled data and context describe a fictional organization: a small nonprofit, based in the state set by `HOME_STATE` (default Ohio), with a publication (magazine/newsletter) whose subscribers form its main donor pipeline.

## What this tool does

A nonprofit development team (Executive Director, Development Director, Development Coordinator) typically keeps donor and prospect information in a CRM (e.g., Salesforce), an email platform (e.g., MailChimp), and a wealth-screening service (e.g., WealthEngine), and relies on manual effort and institutional memory to identify high-potential donors and prioritize outreach.

This tool lets the development team ask natural language questions about their donor data and receive actionable, data-grounded answers. Example queries:

- "Which long-term publication subscribers in NYC are likely to become donors?"
- "Which 5 supporters would be most valuable to meet during an April fundraising trip to DC?"
- "Show me lapsed donors who gave more than $1,000 but haven't donated in 3+ years"
- "What's the geographic distribution of our top 50 donors?"
- "Which subscribers show signs of high giving capacity but have never donated?"

## Architecture

```
User question (Streamlit chat)
        |
        v
LLM API (GPT-5.4 mini by default; GPT-5.4 and Claude models selectable in the UI) with tool use
        |                    \
        v                     v
Python functions that     Knowledge base
query SQLite / pandas     (fundraising best practices, org context,
        |                  injected into system prompt)
        v                     |
Query results returned ------/
to the model
        |
        v
The model generates a natural language response
with data citations + best practice guidance
        |
        v
Displayed in Streamlit UI
(with token usage and cost per response)
```

Key design decisions:
- Structured queries via function calling (not RAG); donor data is tabular, not unstructured text
- The model decides which filters and operations to apply; Python executes them
- SQLite for storage; pandas for in-memory analysis
- Knowledge base loaded as markdown and injected into the system prompt (designed to be replaceable with RAG or a Skill later)
- One set of tool definitions and query functions shared by both providers (OpenAI and Anthropic); only the API call format differs
- Token usage tracked per API call and displayed with each response
- Streamlit for the UI
- No LangChain or LlamaIndex

## Tech stack

- Python 3.11+
- Streamlit (UI)
- OpenAI and Anthropic SDKs (LLM; models listed in `AVAILABLE_MODELS` in `src/config.py`)
- SQLite (data storage)
- pandas (data manipulation and querying)
- plotly (optional charts)

## Project structure

```
nonprofit-donor-analytics/
├── CLAUDE.md                  # This file
├── README.md                  # Setup and usage instructions
├── LICENSE                    # MIT license
├── requirements.txt           # Python dependencies
├── .env.example               # Template for API keys
├── data/
│   ├── generate_mock_data.py  # Script to create synthetic donor database
│   ├── donors.db              # SQLite database (generated)
│   └── data_dictionary.md     # Field definitions and source mappings
├── knowledge/
│   ├── fundraising_best_practices.md  # Core knowledge base document
│   ├── org_context.md                 # Organizational context (fill-in template)
│   ├── app_overview.md                # How the app works
│   └── README.md                      # How the knowledge base works and how to extend it
├── src/
│   ├── app.py                 # Main Streamlit application
│   ├── llm.py                 # LLM integration (OpenAI + Anthropic) and tool definitions
│   ├── queries.py             # Data query functions (the "tools" the model can call)
│   ├── knowledge.py           # Knowledge base loader and formatter
│   ├── prompts.py             # System prompts and prompt templates
│   ├── token_tracker.py       # Token usage tracking and cost estimation
│   ├── usage_store.py         # Persistent SQLite log of all API calls across sessions
│   └── config.py              # Configuration and constants (models, ORG_NAME, HOME_STATE)
└── tests/
    ├── test_queries.py        # Unit tests for query functions
    └── test_scenarios.py      # Behavioral test cases (user scenarios)
```

## Data context

The mock database has 10,000 synthetic records by default (`generate_mock_data.py --num-contacts`), with fields modeled on what a CRM, email platform, and wealth-screening service would provide: giving history, donor status, publication subscription, email engagement, event attendance, giving vehicle, and wealth scores. Donors cluster in `HOME_STATE`, with secondary concentrations in major metro areas. See `data/data_dictionary.md` for field definitions.

## Coding conventions

- Use type hints for all function signatures
- Keep functions small and well-documented; the code should be easy for others to read and modify
- Prefer explicit code over clever abstractions
- Log all LLM calls (input tokens, output tokens, latency) for cost tracking
- Use f-strings for formatting; avoid overly complex string templates
- Error messages should be helpful and suggest next steps
- Comments should explain "why" not "what"
- Never hard-code an organization name, staff names, or location; use `ORG_NAME`, `HOME_STATE`, and `knowledge/org_context.md`

## Important constraints

- Keep API costs low. The default model is `gpt-5.4-mini`; use cheaper models for development and testing, and reserve larger models (GPT-5.4, Claude Sonnet) for checking capability differences.
- All donor data is synthetic. Never store, commit, or display real donor PII.
- The tool should work offline with mock data; real data integration comes later.
- Keep dependencies minimal so the code stays easy to understand and modify.
- Streamlit is the UI framework (not React, not Flask). Keep it simple.

## Common tasks

- **Initial setup**: `pip install -r requirements.txt && cp .env.example .env`
  - Then add `OPENAI_API_KEY` (GPT models) and/or `ANTHROPIC_API_KEY` (Claude models) to `.env`
- **Run the app**: `streamlit run src/app.py`
- **Regenerate mock data**: `python data/generate_mock_data.py`
- **Run tests**: `pytest tests/`
- **Run tests without LLM calls**: `pytest tests/ -k "not llm"`
- **Check API costs**: Token usage is displayed inline with each response and summarized in the sidebar

## What "good" looks like

A good response from this tool:
1. Answers the actual question asked (not a related but different question)
2. Cites specific data (names, amounts, dates) rather than vague summaries
3. Explains its reasoning ("I filtered for donors in NYC zip codes with last gift before 2023...")
4. Acknowledges limitations ("Note: wealth scores are estimates and may not reflect current capacity")
5. Suggests follow-up actions when appropriate ("You might also want to check their email engagement before scheduling meetings")

A bad response:
1. Hallucinated donor names or amounts not in the database
2. Ignored geographic or temporal filters in the question
3. Returned raw data dumps without interpretation
4. Made recommendations without supporting data
5. Failed silently (returned generic text when the query returned no results)
