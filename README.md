# AI Research Assistant
**Live demo:** https://ai-research-assistant-abcd1234.streamlit.app/

Enter a topic, and this app searches the web, collects facts and writes
a short report with source links. It reviews its own report and searches
again if information is missing.

## Workflow

    plan → search → extract → write → review → END
             ↑                           │
             └──────── missing info ─────┘

| Step | What it does |
|---|---|
| Plan | Creates web search queries |
| Search | Fetches web pages with Tavily |
| Extract | Picks out facts and their links |
| Write | Writes the report |
| Review | Checks for missing information |

## Tech stack
- Python
- LangGraph (workflow)
- Groq, model 
- Tavily (web search)
- Streamlit (web interface)

## Run locally
## Limitations
- Reports can contain mistakes. Check the sources.
- Only short extracts of each web page are read.
- Free API tiers have rate limits.
