# Freshstart Cloie Tea

Freshstart Cloie Tea is a LangGraph-based daily technology and AI trend
digest pipeline. It gathers content from developer, news, research, and
community sources, preprocesses the collected items, summarizes each item
with an LLM, and combines the summaries into a readable digest.

## What it does

1. Collects trending items from:
   - Hugging Face daily papers and trending models
   - Lobsters
   - Hacker News
   - GitHub repositories created during the configured period
   - Ars Technica, TechCrunch, The Hacker News, OpenAI, Google AI, and The Verge AI RSS feeds
2. Normalizes every source into a `TrendItem` with `title`, `url`, `source`,
   `description`, `published_at`, and `metadata`. Source-specific fields such
   as score, metrics, topics, and extracted content are preserved in metadata.
3. Downloads article text when available and cleans HTML, Markdown, dates,
   whitespace, and oversized content.
4. Sends items through a LangGraph fan-out workflow. Each item is cleaned and
   summarized independently.
5. Combines the item summaries into a final daily trend digest.
6. Saves collected JSON/TXT files and the generated digest in `output/`.

## Project structure

```text
freshstart cloie tea/
├── collectors/          # Source-specific collectors
│   ├── github_repos.py
│   ├── hackernews.py
│   ├── hf.py
│   ├── lobsters.py
│   └── rss_feeds.py
├── output/              # Collected data and generated digests
├── common.py            # HTTP retries, text extraction, cleaning, and item schema
├── config.py            # Environment variables and pipeline configuration
├── merger.py            # Runs all enabled collectors and writes collection files
├── workflow/             # Modular LangGraph digest workflow
│   ├── digest.py         # Public run_digest entry point
│   ├── graph.py          # Graph construction and model configuration
│   ├── nodes.py          # Preprocessing, cleaning, and digest nodes
│   ├── prompts.py        # LLM prompts
│   ├── state.py          # Shared graph state types
│   ├── storage.py        # Generated digest persistence
│   └── text.py           # LLM response text extraction
├── workflow_v1.ipynb     # Main LangGraph collection preprocessing and digest workflow
└── workflow.ipynb        # Smaller/scaffold notebook
```

## Setup

Run these commands from the project directory:

```powershell
cd "C:\Users\karan\Desktop\langgraph\freshstart cloie tea"

python -m venv .venv
.venv\Scripts\Activate.ps1

python -m pip install httpx trafilatura pymupdf feedparser langchain-core langchain-google-genai langchain-groq langgraph ipykernel fastmcp
```

Create a `.env` file in this directory:

```env
GROQ_API_KEY=your_groq_api_key
GOOGLE_API_KEY=your_google_api_key
GOOGLE_API_KEY_2=your_second_google_api_key
GITHUB_TOKEN=your_optional_github_token
```

API key environment aliases are also supported by `config.py`:

- Groq: `GROQ_API_KEY` or `API_KEY_GROQ`
- Gemini: `GOOGLE_API_KEY`, `GEMINI_API_KEY`, or `GEMNI_API_KEY`
- Secondary Gemini key: `GOOGLE_API_KEY_2`, `GOOGLE_API_KEY2`, or
  `google_api_key2`

The GitHub token is optional, but it increases API rate limits and avoids
frequent unauthenticated GitHub search limits.

## Run the pipeline

### 1. Collect data

```powershell
python merger.py
```

This normally creates:

- `output/collected_data.json` for structured downstream processing
- `output/collected_data.txt` for a human-readable collection

Existing collection files are not silently overwritten by `merger.py`;
numbered filenames are used when an output file already exists.

### 2. Generate the digest

Open `workflow_v1.ipynb` in Jupyter or VS Code and run all cells.

The notebook loads `output/collected_data.json`, preprocesses items, fans out
the summaries through LangGraph, combines them, prints the digest, and saves
it to `output/final_digest.txt`.

To collect enabled sources and generate a digest from the terminal instead:

```powershell
python -u workflow\digest.py
```

The command prints collection and digest progress. Generated files are saved
as `output/final_digest.txt`, then numbered filenames on subsequent runs.

### 3. Serve a streamed digest

From the project directory, start the FastAPI server:

```powershell
uvicorn server.main:app --reload
```

Request `http://127.0.0.1:8000/today-digest` with an SSE-capable client (for
example, `curl -N http://127.0.0.1:8000/today-digest`). The endpoint runs the
configured collectors, applies the notebook preprocessing and LangGraph
workflow, and sends status, digest, completion, or error events as
`text/event-stream`. Digest text is sent in JSON-encoded `digest` event chunks.

### 4. Run the MCP server

The FastMCP server exposes `generate_daily_digest` and uses the same collectors
and digest workflow. It uses STDIO transport, so MCP clients start the process
on demand:

```powershell
python mcp_server.py
```

For Claude Desktop, add an entry like this to
`%APPDATA%\Claude\claude_desktop_config.json`, replacing the paths if your
project or Python environment is elsewhere:

```json
{
  "mcpServers": {
    "cloie-tea-digest": {
      "command": "C:\\Users\\karan\\Desktop\\langgraph\\.langgraph\\Scripts\\python.exe",
      "args": [
        "C:\\Users\\karan\\Desktop\\langgraph\\freshstart cloie tea\\mcp_server.py"
      ]
    }
  }
}
```

Restart Claude Desktop, then ask it to use `generate_daily_digest`. For an MCP
client test that prints progress notifications and the tool result:

```python
import asyncio
from pathlib import Path
from fastmcp import Client

async def show_progress(progress, total, message):
    print(f"{progress}/{total}: {message}" if total else f"{progress}: {message}")

async def main():
    client = Client(Path("mcp_server.py"), progress_handler=show_progress)
    async with client:
        print([tool.name for tool in await client.list_tools()])
        result = await client.call_tool("generate_daily_digest", {})
        print(result.data)

asyncio.run(main())
```

Progress is indeterminate overall because the number of items remaining after
collection and preprocessing is data-dependent. Messages include collector
completion totals and processed-item details where available. MCP clients must
send a progress token and support progress notifications to display these
updates; client UI behavior varies.

The main workflow uses:

- Groq Qwen for item-level cleaning/summarization
- Gemini for item cleaning in `workflow_v1.ipynb`
- Gemini or Groq for the final digest, depending on the notebook configuration

## Configuration

Edit `config.py` to change runtime and collection behavior.

Important sections include:

- `runtime`: HTTP timeout, concurrency, retries, and maximum article size
- `llm_cost`: item limits, source limits, minimum content length, age filtering,
  duplicate filtering, and seen-URL caching
- `output`: collection output directory and JSON/TXT switches
- `sources`: enable or disable each source and adjust limits and thresholds

For example, GitHub collection can be configured with:

```python
"github": {
    "enabled": True,
    "limit": 5,
    "extract_buffer": 5,
    "min_stars": 100,
    "days_back": 7,
},
```

RSS feeds can be enabled or disabled and have their limits changed directly
inside the `sources.rss.feeds` section in `config.py`.

## Output files

The pipeline can produce:

| File | Purpose |
| --- | --- |
| `output/collected_data.json` | Structured items for notebooks and scripts |
| `output/collected_data.txt` | Human-readable collected source material |
| `output/final_digest.txt` | Final generated technology and AI trend digest |
| `output/seen_urls.json` | Cache used to avoid reprocessing the same URLs |

## Notes

- Public APIs and RSS feeds may change or rate-limit requests.
- Failed collectors are isolated so one unavailable source does not stop the
  complete collection run.
- The pipeline uses UTC timestamps throughout.
- Repeated runs may produce different output counts because source availability,
  extraction quality, age limits, and the seen-URL cache vary.
- Keep API keys in `.env` and do not commit that file or generated credentials
  to source control.
