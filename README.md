# LangGraph and LLM Projects Workspace

This repository is a collection of LangChain, LangGraph, RAG, multi-agent,
chatbot, research, and AI application projects. It contains learning notebooks,
small experiments, browser extensions, FastAPI services, and full-stack demos.

## Highlights

- LangGraph agent orchestration and stateful workflows
- Multi-agent research and task-routing systems
- Corrective, self-reflective, graph-based, and document RAG
- YouTube transcript retrieval and question answering
- FastAPI backends and React or JavaScript frontends
- Hugging Face embeddings, FAISS, pgvector, and Supabase
- Google Gemini, Groq, OpenAI, Anthropic, and Hugging Face integrations
- Jupyter notebooks covering LangChain, LangGraph, embeddings, retrieval,
  memory, interrupts, and LLM output handling

## Project structure

```text
LangChain-repo/
├── MA-chatbot/                 # Multi-agent conversational and research chatbot
├── MultiagentLG/               # Deep research API with parallel LangGraph agents
├── RAG-YT-EXT/                 # YouTube RAG Chrome extension
├── cloie tea/                  # Trend collection and MongoDB/API project
├── corrective-rag/             # Corrective RAG notebooks and experiments
├── document-copilot/           # Document retrieval assistant with Supabase
├── documents/                  # Shared reference documents
├── freshstart cloie tea/       # Multi-source daily tech and AI digest pipeline
├── graph+rag_ad/               # Graph and retrieval experiments
├── langchain/                  # LangChain chains, tools, loaders, retrievers, and projects
├── langgraph/                  # LangGraph tutorials and notebook examples
├── langgraph_ragchatbot_yt/    # LangGraph YouTube RAG Chrome extension
├── self-rag/                   # Self-RAG notebook experiments
├── stitch-export/              # Exported UI and asset examples
├── web-app/                    # Small JavaScript web application
├── yt-info-extracter/          # YouTube transcript research and chat application
├── one.ipynb                   # General notebook experiments
└── README.md
```

## Notable projects

### Freshstart Cloie Tea

[freshstart cloie tea/](freshstart%20cloie%20tea/)
collects technology and AI news from Hugging Face, Lobsters, Hacker News,
GitHub, and RSS feeds. It normalizes the items, cleans and extracts text,
summarizes each item through LangGraph, and generates a daily trend digest.
It can be run from the terminal, exposed through a streaming FastAPI endpoint,
or invoked through a FastMCP STDIO server.

```powershell
cd "freshstart cloie tea"
python merger.py
python -u workflow\digest.py
```

See [freshstart cloie tea/README.md](freshstart%20cloie%20tea/README.md).

### Cloie Tea

[cloie tea/](cloie%20tea/) is a FastAPI trend workflow for collecting GitHub
repositories, storing them in MongoDB, and generating digest summaries.

See [cloie tea/README.md](cloie%20tea/README.md).

### MultiagentLG

[MultiagentLG/](MultiagentLG/) is a FastAPI deep-research system with a LangGraph
pipeline for planning, parallel web research, collection, quality critique,
report writing, optional diagram generation, and Markdown file output.

See [MultiagentLG/README.md](MultiagentLG/README.md).

### MA-chatbot

[MA-chatbot/](MA-chatbot/) is a production-oriented multi-agent chatbot that
routes queries among general chat, deep research, RAG, tool-calling, memory,
and verification agents.

See [MA-chatbot/README.md](MA-chatbot/README.md).

### YouTube RAG projects

- [RAG-YT-EXT/](RAG-YT-EXT/) provides a YouTube RAG Chrome extension and FastAPI
  backend.
- [langgraph_ragchatbot_yt/](langgraph_ragchatbot_yt/) implements a production-style
  Manifest V3 extension with LangGraph routing, transcript ingestion, and FAISS.
- [yt-info-extracter/](yt-info-extracter/) is a local YouTube research app with
  transcripts, retrieval, routing, SQLite chat history, exports, and optional web
  search.

### Document Copilot

[document-copilot/](document-copilot/) is a full-stack document question-answering
application with a FastAPI backend, React frontend, Supabase Postgres, pgvector,
Postgres full-text search, and OpenAI.

See [document-copilot/README.md](document-copilot/README.md).

### RAG and LangGraph experiments

- [corrective-rag/](corrective-rag/) explores retrieval evaluation and corrective
  retrieval notebooks.
- [self-rag/](self-rag/) explores self-reflective retrieval and generation steps.
- [graph+rag_ad/](graph+rag_ad/) combines graph and RAG experimentation.
- [langgraph/](langgraph/) contains LangGraph tutorials, persistence, interrupts,
  memory, chatbots, and HITL notebooks.
- [langchain/](langchain/) contains chains, prompts, loaders, splitters,
  retrievers, output parsers, vector stores, and runnable examples.

## Technology stack

- **Languages:** Python and JavaScript/TypeScript
- **AI frameworks:** LangChain and LangGraph
- **Backend:** FastAPI, Uvicorn, and Pydantic
- **Frontend:** React, Vite, Chrome Extension APIs, HTML, and JavaScript
- **RAG:** FAISS, Supabase pgvector, ChromaDB, document chunking, reranking,
  and hybrid retrieval
- **LLM providers:** Google Gemini, Groq, OpenAI, Anthropic, and Hugging Face
- **Search:** Tavily and YouTube transcript APIs
- **Databases:** MongoDB, SQLite, and Supabase/PostgreSQL
- **Development:** Jupyter Notebook, VS Code, Docker, uv, pip, and Node.js

## Getting started

Each project has separate dependencies and configuration. Start with the README
inside the project you want to run.

```powershell
git clone https://github.com/kapilsingh09/LangChain-repo.git
cd LangChain-repo
```

For a Python project:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Projects that use `pyproject.toml` or `uv.lock` may instead use:

```powershell
pip install -e .
# or
uv sync
```

For notebook projects:

```powershell
python -m pip install jupyter
jupyter notebook
```

Create project-local `.env` files and keep secrets out of Git. Common variables
include:

```env
GROQ_API_KEY=your_groq_api_key
GOOGLE_API_KEY=your_google_api_key
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key
HF_TOKEN=your_hugging_face_token
GITHUB_TOKEN=your_github_token
MONGODB_URI=mongodb://localhost:27017
```

Only add variables required by the selected project.

## Choosing a project

- **Learn LangChain or LangGraph:** `langchain/` and `langgraph/`
- **Run a multi-agent system:** `MA-chatbot/` or `MultiagentLG/`
- **Explore RAG:** `corrective-rag/`, `self-rag/`, `RAG-YT-EXT/`, or
  `document-copilot/`
- **Chat with YouTube videos:** `yt-info-extracter/`,
  `langgraph_ragchatbot_yt/`, or `RAG-YT-EXT/`
- **Generate technology trend digests:** `freshstart cloie tea/` or
  `cloie tea/`
- **Build with a React frontend:** `document-copilot/` or project directories
  under `MA-chatbot/` and `MultiagentLG/`

## Repository guidance

- Project dependencies and setup instructions are maintained in each subproject.
- Notebook and sample data folders may contain experimental or incomplete work.
- API keys, databases, downloaded datasets, and generated artifacts should stay
  local unless explicitly intended for sharing.
- Public APIs and model providers may apply rate limits or change behavior.
- Individual projects may have dependencies and licenses independent of the
  rest of the workspace.

## Maintainer

**Kapil Singh**

## License

This workspace does not currently have a single root-level license governing all
projects. Check the relevant project directory before using or redistributing
its contents.
