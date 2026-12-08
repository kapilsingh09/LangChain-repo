# Freshstart Cloie Tea

Freshstart Cloie Tea is a LangGraph-powered pipeline that discovers technology
and AI trends, cleans source material, and produces a daily Markdown digest.
It supports both an interactive notebook workflow and reusable Python entry
points for terminal, HTTP, and MCP clients.

## Features

- Collects GitHub repositories and Hacker News stories concurrently
- Supports optional Hugging Face papers/models, Lobsters, and RSS collectors
- Extracts article text and README content, then removes boilerplate and noise
- Normalizes sources into Pydantic `TrendItem` objects
- Runs item cleaning in a concurrent LangGraph fan-out
- Merges cleaned items into a streamed, categorized Gemini digest
- Saves numbered collection and digest files so previous runs are preserved
- Exposes the workflow as a FastAPI server-sent-events endpoint and FastMCP tool

## Workflow

1. Enabled collectors run concurrently.
2. Items are normalized and source text is extracted where available.
3. `workflow/digest.py` passes the collected items to the LangGraph workflow.
4. Preprocessing applies age, duplicate, source, and item-count limits.
5. Every retained item is cleaned by Gemini `gemini-2.5-flash`.
6. The cleaned items are grouped into batches and summarized by
   Gemini `gemini-3.5-flash-lite`.
7. The result and progress are streamed or saved to `output/final_digest.txt`.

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
├── mcp_server.py        # FastMCP STDIO tool entry point
├── server/
│   └── main.py          # FastAPI SSE digest server
├── workflow/             # Modular LangGraph digest workflow
│   ├── digest.py         # Public run_digest entry point
│   ├── graph.py          # Graph construction and model configuration
│   ├── nodes.py          # Preprocessing, cleaning, and digest nodes
│   ├── prompts.py        # LLM prompts
│   ├── state.py          # Shared graph state types
│   ├── storage.py        # Generated digest persistence
│   └── text.py           # LLM response text extraction
└── workflow_v1.ipynb     # Interactive collection and digest notebook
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

### 1. Collect data only

```powershell
python merger.py
```

This normally creates:

- `output/collected_data.json` for structured downstream processing
- `output/collected_data.txt` for a human-readable collection

Existing collection files are not overwritten; the next numbered
`collected_data_1.txt`, `collected_data_1.json`, and so on are used.

### 2. Generate the digest

Open `workflow_v1.ipynb` in Jupyter or VS Code and run all cells.

The notebook uses the project configuration, loads the modular digest
workflow, and supports an alternative Groq/Gemini notebook setup.

To collect enabled sources and generate a digest directly from the terminal:

```powershell
python -u workflow\digest.py
```

The command prints collection and digest progress. Generated digests are saved
as `output/final_digest.txt`, then `output/final_digest_1.txt`,
`output/final_digest_2.txt`, and so on.

### 3. Serve a streamed digest

From the project directory, start the FastAPI server:

```powershell
uvicorn server.main:app --reload
```

Request `http://127.0.0.1:8000/today-digest` with an SSE-capable client (for
example, `curl -N http://127.0.0.1:8000/today-digest`). The endpoint runs the
configured collectors, applies the notebook preprocessing and LangGraph
workflow, and sends status, digest, completion, or error events as
`text/event-stream`. Digest text is sent in JSON-encoded `digest` event chunks. Other event types
are `status`, `done`, and `error`.

### 4. Run the MCP server

The FastMCP server exposes `generate_daily_digest` and uses the same collectors
and digest workflow. It uses STDIO transport, so MCP clients start the process
on demand:

```powershell
python mcp_server.py
```

For a FastMCP-capable client such as Claude Desktop, add an entry like this
to `%APPDATA%\Claude\claude_desktop_config.json`, replacing the paths for
your environment:

```json
{
  "mcpServers": {
    "cloie-tea-digest": {
      "command": "C:\\Users\\karan\\Desktop\\langgraph\\freshstart cloie tea\\.venv\\Scripts\\python.exe",
      "args": [
        "C:\\Users\\karan\\Desktop\\langgraph\\freshstart cloie tea\\mcp_server.py"
      ]
    }
  }
}
```

Restart the client, then ask it to use `generate_daily_digest`. For an MCP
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

The Python workflow currently uses Gemini only:

- `gemini-2.5-flash` cleans individual collected items.
- `gemini-3.5-flash-lite` generates and merges the final digest.

The notebook contains an optional Groq setup for experimentation.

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

The default configuration enables GitHub and Hacker News. Hugging Face,
Lobsters, and the RSS source group are disabled until explicitly enabled.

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
