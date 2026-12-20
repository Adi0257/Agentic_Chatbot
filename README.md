# End-to-End Agentic AI Chatbot (LangGraph + Groq + Streamlit)

An end-to-end stateful **Agentic AI** web application built with **LangGraph**, **LangChain**, **Groq LLMs**, **Tavily Search**, and **Streamlit**. It demonstrates modular graph-based AI workflows across three interactive use cases: a standard conversational chatbot, a tool-calling web-search chatbot, and an automated AI News explorer & summarizer.

---

## Features

- **Basic Chatbot** — Stateful conversational agent powered by Groq LLMs (`ChatGroq`) via a simple LangGraph `START -> chatbot -> END` graph.
- **Chatbot With Web** — Tool-calling ReAct-style agent that integrates **Tavily Search** (`TavilySearchResults`) using LangGraph `ToolNode` and `tools_condition` to decide when to fetch live web information before answering.
- **AI News Explorer** — Automated multi-step pipeline (`fetch_news -> summarize_news -> save_results`) that searches recent AI news via `TavilyClient`, summarizes articles by date in Markdown using the selected LLM, saves the output under `AINews/<frequency>_summary.md` (`daily`, `weekly`, `monthly`), and renders it in the UI.
- **Configurable Streamlit UI** — Sidebar controls driven by `uiconfigfile.ini` for selecting the LLM provider, model, use case, API keys, and AI News time frame.

---

## Architecture & Workflows

### 1. Basic Chatbot
```text
START ──▶ chatbot (BasicChatbotNode) ──▶ END
```

### 2. Chatbot With Web
```text
START ──▶ chatbot (ChatbotWithToolNode) ──(tools_condition)──▶ tools (TavilySearchResults) ──┐
               ▲                                                                              │
               └──────────────────────────────────────────────────────────────────────────────┘
               │
               └──(no tool calls)──▶ END
```

### 3. AI News
```text
START ──▶ fetch_news ──▶ summarize_news ──▶ save_results ──▶ END
```
- **`fetch_news`**: Queries Tavily News API for `"Top Aritificial Intelligence News from India and globally"` filtered by `Daily` (1 day), `Weekly` (7 days), or `Monthly` (30 days).
- **`summarize_news`**: Formats retrieved articles and invokes the LLM to generate a date-sorted Markdown summary.
- **`save_results`**: Writes the Markdown report to `./AINews/{frequency}_summary.md` (UTF-8 encoded) and displays it in Streamlit.

---

## Project Structure

```text
AgenticChatbot/
├── app.py                                      # Application entry point
├── requirements.txt                            # Python dependencies
├── README.md                                   # Project documentation
├── AINews/                                     # Generated AI news Markdown summaries
│   ├── daily_summary.md
│   ├── weekly_summary.md
│   └── monthly_summary.md
└── src/
    ├── __init__.py
    └── langgraphahenticai/
        ├── __init__.py
        ├── main.py                             # App orchestrator (UI -> LLM -> Graph -> Display)
        ├── graph/
        │   ├── __init__.py
        │   └── graph_builder.py                # GraphBuilder for all three LangGraph workflows
        ├── LLMS/
        │   ├── __init__.py
        │   └── groqllm.py                      # ChatGroq initialization & API key validation
        ├── nodes/
        │   ├── __init__.py
        │   ├── basic_chatbot_node.py           # BasicChatbotNode
        │   ├── chatbot_with_Toolnode.py        # ChatbotWithToolNode (tool-bound LLM)
        │   └── ai_news_node.py                 # AINewsNode (fetch, summarize, save)
        ├── state/
        │   ├── __init__.py
        │   └── state.py                        # LangGraph State TypedDict with add_messages
        ├── tools/
        │   ├── __init__.py
        │   └── search_tool.py                  # TavilySearchResults & ToolNode factory
        └── ui/
            ├── __init__.py
            ├── uiconfigfile.ini                # UI options (title, LLMs, models, use cases)
            ├── uiconfigfile.py                 # ConfigParser wrapper
            └── streamlitui/
                ├── loadui.py                   # Sidebar & UI controls
                └── display_result.py           # Stream/invoke results & render in Streamlit
```

---

## Tech Stack

- **Orchestration:** `langgraph`, `langchain`, `langchain-core`, `langchain-community`
- **LLM Integration:** `langchain-groq` (Groq API)
- **Web Search:** `tavily-python`
- **Vector Store / Embeddings:** `faiss-cpu`, `langchain-openai`
- **Frontend:** `streamlit`

---

## Prerequisites

- **Python 3.10+** (tested with Python 3.11)
- **Groq API Key** — Get one from [Groq Console](https://console.groq.com/keys)
- **Tavily API Key** *(required for `Chatbot With Web` and `AI News`)* — Get one from [Tavily](https://app.tavily.com/home)

---

## Setup & Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd AgenticChatbot
   ```

2. **Create and activate a virtual environment**
   ```bash
   # Windows (PowerShell)
   python -m venv env
   .\env\Scripts\Activate.ps1

   # macOS / Linux
   python -m venv env
   source env/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

---

## Running the Application

Start the Streamlit server from the project root:

```bash
streamlit run app.py
```

Then open the local URL shown in the terminal (by default `http://localhost:8501`).

### Using the App
1. **Select LLM**: Choose `Groq` from the sidebar dropdown.
2. **Select Model**: Pick a Groq model (e.g., `openai/gpt-oss-20b`, `openai/gpt-oss-120b`, or `qwen/qwen3.8-27b`).
3. **API Key**: Enter your `GROQ_API_KEY`.
4. **Select Usecase**:
   - **Basic Chatbot**: Type a message in the chat input at the bottom.
   - **Chatbot With Web**: Enter your `TAVILY_API_KEY` in the sidebar, then ask questions requiring live web search.
   - **AI News**: Enter your `TAVILY_API_KEY`, choose a time frame (`Daily`, `Weekly`, or `Monthly`), and click **Fetch Latest AI News**.

---

## Configuration

UI dropdown options and the page title are managed in [`src/langgraphahenticai/ui/uiconfigfile.ini`](src/langgraphahenticai/ui/uiconfigfile.ini):

```ini
[DEFAULT]
PAGE_TITLE = LangGraph: Build Stateful Agentic AI graph
LLM_OPTIONS = Groq, Openai, Google Gemini
USECASE_OPTIONS = Basic Chatbot, Chatbot With Web, AI News
GROQ_MODEL_OPTIONS = openai/gpt-oss-20b, openai/gpt-oss-120b, qwen/qwen3.8-27b
```
