# AI Research Assistant

Enter a topic, and this app searches the web, collects facts and writes
a short report with source links. It reviews its own report and searches
again if information is missing.

## Workflow

    plan → search → extract → write → review → END
             ↑                           │
             └──────── missing info ─────┘
## Steps
1.Plan-Creates web search queries 
2. Search-Fetches web pages with Tavily 
3. Extract-Picks out facts and their links 
4. Write-Writes the report 
5. Review-Checks for missing information 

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
