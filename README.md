<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:6366f1,100:ec4899&height=220&section=header&text=Local%20AI%20Agent&fontSize=60&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=Python%20%C2%B7%20Ollama%20%C2%B7%20Tool%20Calling%20%E2%80%94%20built%20from%20scratch&descAlignY=55&descSize=20" width="100%"/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=22&duration=3000&pause=800&color=A78BFA&center=true&vCenter=true&width=750&lines=An+AI+agent+that+runs+100%25+on+your+laptop+%F0%9F%92%BB;No+paid+API+key.+No+agent+framework.;It+remembers%2C+uses+tools+and+chains+them+%F0%9F%94%A7;Built+from+scratch+with+python-ai-agent-ollama" alt="Typing SVG"/>

<br/><br/>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Local_LLM-000000?style=for-the-badge&logo=ollama&logoColor=white)
![OpenAI API](https://img.shields.io/badge/OpenAI--compatible-API-412991?style=for-the-badge&logo=openai&logoColor=white)
![Qwen3](https://img.shields.io/badge/Model-qwen3:4b-6366f1?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge)

<br/>

| Playlist | What it covers |
|---|---|
| ![YouTube](https://img.shields.io/badge/YouTube-FF0000?style=flat&logo=youtube&logoColor=white) [**AI Fundamentals**](https://www.youtube.com/watch?v=fMHGSx8B9gs&list=PLUqOqHuQynYk) | Tokens, embeddings, vector databases and RAG. Watch this first if the basics are new to you |
| ![YouTube](https://img.shields.io/badge/YouTube-FF0000?style=flat&logo=youtube&logoColor=white) [**Advanced AI**](https://www.youtube.com/watch?v=f0HBW-47wwU&list=PLGSKQmIKK2zQ) | This project, built step by step |


</div>

<br/>

## 🚀 What is this?

<img src="https://github.com/MAZHARMIK/Interview_DS_Algo/blob/master/codestorywithmik.png?raw=true" align="right" width="320"/>

A **local AI agent built from scratch in Python**. It talks to a model running on [Ollama](https://ollama.com) through the OpenAI-compatible API, so there is **no paid key and no framework** hiding the logic.

It remembers the conversation, **saves every chat to disk so you can resume it later**, follows a system prompt, streams its answers, and can use tools **in several steps**. Its tools come from **two places**: some are plain Python functions in `tools.py`, and some come from an **MCP server**, a separate program the agent starts and talks to. It can also **answer from your own documents (RAG)**: it searches a small knowledge base, answers only from what it finds, cites the source, and says so when the documents do not contain the answer.

> 🎬 Built as part of the **Advanced AI** series on [codestorywithMIK](https://www.youtube.com/@codestorywithMIK).

> 📚 **New to AI?** Start with the [AI Fundamentals playlist](https://www.youtube.com/watch?v=fMHGSx8B9gs&list=PLUqOqHuQynYk) (tokens, embeddings, vector databases, RAG), then follow the [Advanced AI playlist](https://www.youtube.com/watch?v=f0HBW-47wwU&list=PLGSKQmIKK2zQ) where this project is built step by step.

> [!NOTE]
> 🌱 **Work in progress:** This project keeps evolving as the Advanced AI playlist moves ahead. RAG, saved chats and an MCP client are already inside the agent, and the videos also cover vector databases (Chroma) and building MCP servers. More features will be added as the playlist continues.

<br clear="right"/>

<br/>

## 🎥 See it in action

<img width="757" height="317" alt="Screenshot 2026-10-20 at 1 54 28 AM" src="https://github.com/user-attachments/assets/f314ca05-5399-4e96-9ae8-32515d55a235" />

<!-- RAG SCREENSHOT: drag a screenshot of a company question here -->
<img width="1399" height="321" alt="image" src="https://github.com/user-attachments/assets/7aa528a4-41bf-4cab-a34d-b4755664f2d4" />

<!-- SAVED CHATS SCREENSHOT: drag a screenshot of /chats or "Continue your last chat?" here -->

<!-- MCP SCREENSHOT: drag a screenshot of a question that shows both 🔌 (MCP) and 🔧 (local) debug lines here -->

<div align="center"><sub>The grey lines are the debug trace: you can watch the agent think. 🔌 marks a tool that ran through MCP, and 🔧 marks a local tool.</sub></div>


<br/>

## ✨ Features

| | Feature | Details |
|---|---|---|
| 🧠 | **Conversation memory** | The full history is sent on every call, because the model itself has no memory |
| 💬 | **Saved chats** | Every chat is saved as its own JSON file in `chat_history/`, after every completed turn. Close the agent, come back later, and continue |
| ▶️ | **Continue or start fresh** | At start the agent asks "Continue your last chat?". Fresh is the default, and resuming is a choice |
| ⌨️ | **Chat commands** | `/new` starts a fresh chat, `/chats` lists saved chats, `/resume` picks one. These are handled by our code, so the model never sees them |
| 🧷 | **Safe writes** | A chat is written to a temporary file first and then swapped in with `os.replace`, so a crash while writing cannot destroy the saved chat |
| 🚫 | **System prompt is never saved** | It is built from code on every start, so editing the prompt applies to old chats too |
| 🎭 | **System prompt** | Sets the agent's behavior and style |
| 🔧 | **Tool calling** | Tools are described with JSON schema and run by our own code |
| 🔗 | **Chained tool calls** | A loop with a step limit (`MAX_STEPS = 5`) so it can never run forever |
| 📝 | **Required parameters** | `get_city_weather` needs a `city`, declared in the schema |
| 🛡️ | **Safe errors** | Tool failures, local or MCP, go back to the model as text, so the program does not crash |
| 🪲 | **Debug trace** | Grey step-by-step logs, switched on with `DEBUG=True`. 🔧 marks a local tool and 🔌 marks a tool that ran through MCP |
| ⚡ | **Streaming responses** | The reply is printed token by token as the model generates it, so you do not wait for the full answer |
| ⏹️ | **Stop with Ctrl+C** | Press `Ctrl+C` while the assistant is answering to stop the stream. The partial reply is kept in the history and you can ask the next question |
| 🧵 | **Streamed tool calls** | Tool requests arrive in small chunks while streaming. The code stitches them together, including several tool calls in one step |
| 🚧 | **Step-limit fallback** | If the model has not given a final answer after `MAX_STEPS`, you get a clear "could not finish" message instead of a hang |
| 📚 | **Agentic RAG** | The model decides when to call `search_knowledge_base`. Our code runs the search, so the model never touches the vector store |
| ✂️ | **Chunking with metadata** | Each document is split at blank lines, one section per chunk, with the heading kept inside. Every chunk carries `source` and `chunk_id` |
| 💾 | **Saved vector store** | Chunks are embedded once and saved to `vector_store.json`, so the next start loads instantly with no re-embedding |
| 📎 | **Grounded answers with citations** | Company answers come only from the retrieved text, with a source like `(leave_policy.txt #3)` |
| 🔌 | **MCP client** | The agent starts an MCP server, discovers its tools, and runs them. Today the utility server provides `get_current_time` and `get_user_city` |
| 🌉 | **Sync/async bridge** | A helper thread keeps one MCP connection open, so the server starts once and not on every tool call |
| 🚦 | **Tool router** | One small function sends each tool call to the MCP server or to a local function, so the chat loop never knows the difference |
| 🧹 | **Clean shutdown** | `atexit` closes the MCP connection, and `keep_alive=False` makes the server stop with it |
| 🧰 | **Standalone MCP servers** | Three FastMCP servers in `mcp_servers/`. The agent uses the utility one. The weather and knowledge base servers are standalone examples, and the agent keeps those two tools local on purpose |
| 📦 | **Self-contained server** | The knowledge base MCP server has its own folder and its own copy of `rag.py`, so it does not depend on the agent's files |
| 🧪 | **Chroma example** | One standalone script in `code_snippets/` shows a vector database with our own embeddings and persistence. Not wired into the agent |

<br/>

## 🧩 How it works

The model **never runs code**. It only asks for a tool. Our Python code runs it, either as a local function or through an MCP server, sends the result back, and the loop repeats until the model answers in plain text.

```mermaid
flowchart LR
    U([You]) --> M[simple_ai_assistant.py]
    M <-->|save and load chats| MEM[memory.py]
    MEM --> CH[chat_history/*.json]
    M -->|history and tool list| L{{LLM on Ollama}}
    L -->|tool request| RT{router}
    RT -->|local tool| R[tools.run_tool]
    RT -->|MCP tool| MC[mcp_client.py]
    R --> T2[get_city_weather]
    R --> T4[search_knowledge_base]
    T4 --> K[rag.py]
    K --> V[vector_store.json]
    MC -->|stdio| S[utilityServer.py MCP server]
    S --> T1[get_current_time]
    S --> T3[get_user_city]
    T1 -->|result as text| M
    T2 -->|result as text| M
    T3 -->|result as text| M
    T4 -->|top 2 chunks| M
    L -->|final answer| A([Assistant])
```

<details>
<summary><b>📖 The 4-step loop in words (click to expand)</b></summary>

1. We send the conversation plus the list of tools to the model. The list holds our local tools **and** the tools discovered from the MCP server.
2. The model replies with a **request** such as `get_city_weather(city="Bangalore")`, not an answer.
3. Our code runs the real function (a local one, or one on the MCP server) and sends the result back with the `tool` role.
4. The model reads the result and either asks for another tool or writes the final answer.

This repeats up to `MAX_STEPS` times per question.

</details>

> ⚡ **Streaming:** each call to the model is made with `stream=True`. Text is printed as soon as it arrives, while any tool request is collected piece by piece and run only after the stream ends.

<br/>

## 🔌 MCP in the agent

**MCP** (Model Context Protocol) is an open standard for how an AI application finds and uses tools that live in a **separate program**, called an MCP server. Here the agent is the **MCP client**, and the server is a small program built with [FastMCP](https://gofastmcp.com).

### Which tool runs where

The agent is a **hybrid**. Tools you own can stay local, and tools that live elsewhere can come through MCP. The model cannot tell the difference.

| Tool | Runs | Debug line |
|---|---|---|
| `get_current_time` | On the **MCP utility server** | 🔌 `... [via MCP]` |
| `get_user_city` | On the **MCP utility server** | 🔌 `... [via MCP]` |
| `get_city_weather` | **Locally**, from `tools.py` | 🔧 |
| `search_knowledge_base` | **Locally**, from `tools.py` | 🔧 |

A question like *"What is the weather in my city?"* uses both: `get_user_city` through MCP, then `get_city_weather` locally.

### How `mcp_client.py` works

The agent is written in the ordinary, **synchronous** style, one line after another. The MCP client is **asynchronous**: it needs `await`, which only works inside `async` functions. `mcp_client.py` bridges the two with a **helper thread**:

- A helper thread runs an event loop forever and owns **one open connection** to the MCP server.
- The agent hands it a job with `asyncio.run_coroutine_threadsafe(...)` and waits for the answer with `.result()`.
- The server starts **once**, when the agent starts, and not on every tool call.

| Piece | What it does |
|---|---|
| `start()` | Starts the helper thread, connects to the server, asks "what tools do you have?", and converts each tool into the format our model reads |
| `TOOLS` | The converted MCP tools. The agent adds them to its own local tools |
| `NAMES` | The names of the MCP tools. The router uses it |
| `run_tool(tool_call)` | Runs one tool on the server and returns the answer as plain text. A failure comes back as text too, so the agent does not crash |
| `stop()` | Closes the connection, so the server stops |

**The router** lives in `simple_ai_assistant.py`:

```python
def run_tool(tool_call):
    if tool_call.function.name in mcp_client.NAMES:
        return mcp_client.run_tool(tool_call)     # an MCP tool: ask the server
    return run_local_tool(tool_call)              # our own function
```

The chat loop calls `run_tool(tool_call)` as before, so it did not have to change.

**Stopping the server.** `atexit.register(mcp_client.stop)` closes the connection when the program ends. The connection is opened with `keep_alive=False`, because by default FastMCP keeps a stdio server running after its connection closes. On the author's Mac, closing the connection with the default setting left the server running until the program ended, and with `keep_alive=False` it stopped.

> 🧪 These behaviours were tested **on a Mac, with `fastmcp` 4.2.6 and Python 3.14**. Ctrl+C and process behaviour may differ on Windows and Linux.

> ⏳ The agent starts about a second slower than before, because it starts the MCP server first. You will see a `Starting MCP server` line from the server at launch.

<br/>

## 🧰 MCP servers

Three FastMCP servers live in `mcp_servers/`:

| Server file | Tools | Used by the agent? |
|---|---|---|
| `mcp_servers/utilityServer.py` | `get_current_time`, `get_user_city` | **Yes**, started by `mcp_client.py` |
| `mcp_servers/weatherServer.py` | `get_city_weather(city)` | No. A standalone example. Needs internet (`wttr.in`) |
| `mcp_servers/knowledgeBase/knowledgeBaseServer.py` | `search_knowledge_base(query)` | No. A standalone example. Needs Ollama running and the vector store. Returns the top 2 chunks, each labelled with its source |

> The agent keeps `get_city_weather` and `search_knowledge_base` **local on purpose**. The two other servers show how the same tools can be offered through MCP, and you can test them with the client below.

### Try them with the test client

```bash
python3 code_snippets/mcp_client_test.py
```

`code_snippets/mcp_client_test.py` is a small client. It connects to one server, lists its tools, and calls each one. **You never start a server yourself**: the client starts it as a helper program (a subprocess) and talks to it over stdio.

Open the file and set two lines at the top:

| To test | `SERVER_FILE` | `SAMPLE_INPUTS` |
|---|---|---|
| Utility server | `"mcp_servers/utilityServer.py"` | `{}` |
| Weather server | `"mcp_servers/weatherServer.py"` | `{"get_city_weather": {"city": "Delhi"}}` |
| Knowledge base server | `"mcp_servers/knowledgeBase/knowledgeBaseServer.py"` | `{"search_knowledge_base": {"query": "How many weeks of maternity leave do I get?"}}` |

`SAMPLE_INPUTS` holds the inputs for tools that need them. A tool that is not listed is called with no inputs.

### Rules for servers that talk over stdio

A server started over stdio talks to its client through three pipes:

| Pipe | What travels | Safe to `print` to? |
|---|---|---|
| `stdin` | The client's requests | n/a |
| `stdout` | The server's replies, in the JSON-RPC message format | **No.** This pipe is for protocol messages only |
| `stderr` | Logs and notes for a human | **Yes** |

[MCP's own guide](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server) says to never write to stdout in a stdio server, and to keep `print()` out of it entirely. So the servers here use Python's `logging` instead:

```python
import logging

logger = logging.getLogger(__name__)

logger.info("Searching the knowledge base")   # goes to stderr, not stdout
```

Python hides `info` notes unless logging is configured, so you will not see these notes on screen by default. That is expected.

### A self-contained knowledge base server

`mcp_servers/knowledgeBase/` has **its own copy of `rag.py`** next to the server file. A server should not depend on the agent's folders, and Python looks for imports first in the folder of the script it started, so `from rag import search` works with no extra setup.

> The copy reads the same `.env` and the same `knowledge_base/vector_store.json` as the agent. Run everything **from the project root**, because those paths are relative.

<br/>

## 💬 Saved chats (persistent memory)

Memory is just the `messages` list. So **saving memory means saving that list** to a file, and loading memory means reading it back. `memory.py` does exactly that, with one JSON file per chat.

```text
chat_history/
├── 2026-11-14_10-30-05.json
└── 2026-11-15_09-12-41.json
```

Each file looks like this:

```json
{
  "title": "My name is Mazhar",
  "updated": "2026-11-14 10:32:05",
  "messages": [ ...the conversation, without the system message... ]
}
```

**How it behaves**

| Moment | What happens |
|---|---|
| **Start** | If saved chats exist, the agent asks `Continue your last chat "..."? (y/n)`. Answer `y` to resume, anything else starts a fresh chat |
| **After every completed turn** | The whole conversation is saved. A new chat gets a new file named by the time it started |
| **`/new`** | Starts a fresh chat. The old chat stays saved |
| **`/chats`** | Lists saved chats, most recently updated first, with title, message count and last updated time |
| **`/resume`** | Shows the list and asks for a chat number to continue |

Commands are not case sensitive, and they are handled by our code, so the model never sees them.

**Design choices**

- **Only complete turns are saved.** A tool request is never written without its result, so a saved chat is always a valid history.
- **The system prompt is not saved.** It is rebuilt from code on every start, so editing the prompt in `simple_ai_assistant.py` also applies to old chats.
- **Safe write.** `memory.py` writes to a `.tmp` file first, then replaces the real file in one step.
- **The title** is the first message of the chat, cut to 40 characters.

This is **short-term memory**: one conversation at a time. Remembering facts across all chats would be a separate feature.

<br/>

## 📚 How RAG works here

RAG (Retrieval-Augmented Generation) means: **find the relevant text from our own data first, and give it to the model, so it answers from that text.** Three workers do three different jobs:

| Worker | Job |
|---|---|
| **Embedding model** (`nomic-embed-text`) | Turns text into vectors. It does not search |
| **Our Python code** (`rag.py`) | Compares vectors with cosine similarity, ranks the chunks, returns the top 2 |
| **Chat model** (`qwen3:4b`) | Reads the returned chunks and writes the answer |

**The LLM never searches. Our Python code does.**

| Phase | When | What happens |
|---|---|---|
| **Indexing** | Once, on the first start | Load the `.txt` files, split into chunks, embed every chunk, save to `knowledge_base/vector_store.json` |
| **Querying** | Every company question | The model calls `search_knowledge_base`, our code embeds the question, finds the top 2 chunks and returns them as a tool message. The model answers from them |

The retrieved chunks are the "augmented" part: they are added to what the model reads, only for that one call. RAG teaches the model nothing permanently.

> 💡 **When you add a tool, update the system prompt too.** If the system prompt says tools are only for time and weather, the model may never call the knowledge base tool.

## 🗂️ Knowledge base

The sample knowledge base is a **fake company, Zorvex Technologies**, so the model cannot know its facts from training. It lives in `knowledge_base/`:

| File | Topic |
|---|---|
| `leave_policy.txt` | Casual, earned, sick, maternity, paternity, bereavement leave |
| `medical_policy.txt` | Insurance, claims, long medical leave, maternity cover |
| `hr_docs.txt` | Working hours, work from home, onboarding, reviews, notice period |
| `hiring_process.txt` | Interview stages, offer, referral bonus, joining |
| `tech_docs.txt` | Code review, deployments, branches, on-call |
| `rca_docs.txt` | A root cause analysis report (INC-4021) |
| `travel_expense.txt` | Reimbursement, flights, daily allowance, receipts |

**To add your own document:**

1. Create a `.txt` file in `knowledge_base/`.
2. Write a heading line first, then the text, with **one blank line between sections**. Each section becomes one chunk.
3. **Delete `knowledge_base/vector_store.json`** and run the agent. It rebuilds the store.

**Try these questions:**

- `How many weeks of maternity leave do I get?`
- `How do I get my money back after a business trip?`
- `How much sick leave do I get, and what if I need more?`
- `What are the core working hours at Zorvex, and what time is it now?`
- `What was the root cause of INC-4021?`
- `What is the weather in my city?` (uses an MCP tool and a local tool)
- `What is the company's policy on pet insurance?` (not in any document)
- `What is Python?` (general question, no search)

## 🧪 Vector database example (Chroma)

The agent keeps its vectors in a simple JSON file, `vector_store.json`, so you can see exactly what is inside. A **vector database** does the same job with more features: saving to disk, fast approximate search, update and delete by ID, metadata filtering and scale.

`code_snippets/chroma_simple.py` is a small standalone example of [Chroma](https://www.trychroma.com/), a free vector database that runs on your laptop. It:

- embeds four sample chunks with our own `nomic-embed-text` model,
- stores them with `PersistentClient` (saved to the `chromadbStorage/` folder),
- uses cosine distance,
- and searches with `query_embeddings`, so the question and the chunks use the same embedding model.

`upsert` makes the script safe to re-run, because it updates an ID that already exists instead of failing.

```bash
pip install chromadb
python3 code_snippets/chroma_simple.py
```

> The agent itself **does not use Chroma**. Only `rag.py` would need to change, because the tool just calls `search()`. `chromadb` is not in `requirements.txt`, because the agent does not need it.

## 🛠️ Available tools

| Tool | What it does | Runs |
|---|---|---|
| `get_current_time` | Returns the current local date and time | MCP utility server |
| `get_user_city` | Returns the user's city (hard-coded to `Bangalore` as a demo value) | MCP utility server |
| `get_city_weather(city)` | One-line weather from the free `wttr.in` service | Local (`tools.py`) |
| `search_knowledge_base(query)` | Searches the company documents and returns the top 2 matching chunks, each labelled with its source | Local (`tools.py`) |

<br/>

## ⚡ Quick start

**Prerequisites:** Python 3.10+ and [Ollama](https://ollama.com/download) installed and running.

```bash
# 1. Download the chat model and the embedding model
ollama pull qwen3:4b
ollama pull nomic-embed-text

# 2. Get the code
git clone https://github.com/MAZHARMIK/python-ai-agent-ollama.git
cd python-ai-agent-ollama

# 3. Create and activate a virtual environment
python -m venv .venv
# Windows:    .venv\Scripts\activate
# Mac/Linux:  source .venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Create your settings file
cp .env.example .env        # Windows: copy .env.example .env

# 6. Run (from the project root)
python simple_ai_assistant.py
```

Type `exit`, `quit`, `bye` or `goodbye` to stop. Chat commands: `/new`, `/chats`, `/resume`.

> ⏳ **First start:** the agent builds the vector store once (it embeds every chunk), so expect a short pause before the first prompt. Later starts load `vector_store.json` instantly.

> 🔌 **Every start:** the agent starts the MCP utility server for you, so you will see a `Starting MCP server` line, and the start takes about a second longer. You never start a server yourself.

> 💬 **Next starts:** if you have saved chats, the agent asks whether to continue the last one. Your chats are saved in `chat_history/`.

> 📂 Always run the agent **from the project root**, because paths in `.env` and the server path in `mcp_client.py` are relative to it.

<br/>

## ⚙️ Configuration

Settings live in `.env` (see `.env.example`):

| Name | Meaning |
|---|---|
| `BASE_URL` | OpenAI-compatible endpoint. For Ollama: `http://127.0.0.1:11434/v1` |
| `API_KEY` | Required by the client, ignored by Ollama. Any dummy value works |
| `MODEL` | Exact model name from `ollama list`. It must support tool calling |
| `DEBUG` | Set to `True` (capital T) to show the grey debug trace |
| `EMBED_MODEL` | The embedding model, for example `nomic-embed-text`. This is **not** the chat model |
| `KB_FOLDER` | Folder with your `.txt` documents. Default: `knowledge_base` |
| `VECTOR_STORE_FILE` | Where the embedded chunks are saved. Default: `knowledge_base/vector_store.json` |
| `CHAT_FOLDER` | Folder where saved chats go, one JSON file per chat. Set it to `chat_history` |

> 💡 Rules for `.env`: `NAME=value`, no spaces around `=`, no quotes. Restart the program after editing it.

> 🔌 The MCP knowledge base server (the standalone example) reads the same `.env`, so it uses the same `BASE_URL`, `API_KEY`, `EMBED_MODEL`, `KB_FOLDER` and `VECTOR_STORE_FILE`.

<br/>

## ➕ Add your own tool

There are two ways. Pick one.

**A. A local tool: three changes in `tools.py`**, and the chat loop stays untouched:

1. ✍️ Write the Python function.
2. 📋 Add its description to the `TOOLS` list (name, description, parameters, `required`).
3. 🗺️ Register it in `FUNCTION_NAME_TO_FUNCTION_MAP`.

**B. An MCP tool: add a function to the server.** Open `mcp_servers/utilityServer.py` and add a function with the `@mcp.tool()` decorator, a **docstring** (it becomes the tool's description) and **type hints** (they become the input schema). The agent discovers it the next time it starts, so `tools.py` does not change.

> The `description` matters: the model reads it to decide when to use the tool.  
> Also check the system prompt in `simple_ai_assistant.py`, so it does not tell the model to avoid your new tool.

<br/>

## 📁 Project structure

```text
python-ai-agent-ollama/
├── simple_ai_assistant.py    chat loop, streaming, the agent loop, the tool router and the /new /chats /resume commands
├── tools.py                  local tools (weather, knowledge base), TOOLS schema, run_tool()
├── mcp_client.py             starts the MCP utility server, discovers and runs its tools, stops it
├── rag.py                    chunking, embeddings, vector store and search()
├── memory.py                 save_chat(), load_chat(), list_chats() for saved chats
├── mcp_servers/              MCP servers built with FastMCP
│   ├── utilityServer.py      get_current_time, get_user_city (used by the agent)
│   ├── weatherServer.py      get_city_weather (standalone example)
│   └── knowledgeBase/
│       ├── knowledgeBaseServer.py   search_knowledge_base (standalone example)
│       └── rag.py                   the server's own copy of rag.py (self-contained)
├── knowledge_base/
│   ├── *.txt                 the 7 sample documents (Zorvex Technologies)
│   └── vector_store.json     generated on the first run (not committed)
├── chat_history/             one JSON file per saved chat (generated, not committed)
├── Utilities/
│   └── utilities.py          grey debug log() helper
├── code_snippets/            scratch experiments from the videos, including a Chroma example and the MCP test client (not imported by the agent)
├── .env.example              settings template
├── requirements.txt          dependencies
└── LICENSE                   MIT
```

<br/>

## ⚠️ Honest limitations

- Saved chats keep growing and the history is not trimmed. Resuming a very long chat can exceed the model's context window, and nothing warns you yet.
- Chats are saved as **plain text** on disk, including tool results and retrieved document chunks. `chat_history/` is git-ignored, but nothing is encrypted. Chat titles are your first message, so they can contain private text.
- A saved chat can hold **old tool results**. If a document changes later, the old answer in that chat still quotes the old text.
- This is short-term memory only: one conversation at a time. The agent does not carry facts from one chat to another.
- A damaged chat file can stop the agent at startup. If that happens, delete that file from `chat_history/`.
- Two copies of the agent running at once can overwrite each other's chat file.
- Small local models can pick the wrong tool or skip arguments. A larger model is more reliable. They can also reuse an old answer from the chat instead of calling a tool again, or add a citation where there is no document.
- `get_user_city` is a hard-coded demo value. In a real app it would come from a profile or database.
- The weather tool needs internet, and `wttr.in` is a free service that can be slow or down.
- Tool output is not treated as untrusted, which is why the tools are read-only. Only put documents you trust in the knowledge base.
- If you press `Ctrl+C` while the model is answering, any half-received tool request is dropped and only the partial text is kept in the history. Pressing `Ctrl+C` at the `MIK:` prompt ends the program, and your last completed turn is already saved.
- The vector store can go stale. Editing a document or changing `EMBED_MODEL` does not rebuild it automatically. Delete `vector_store.json` to rebuild.
- There is no score threshold. The search always returns the top 2 chunks, even when none is relevant. Saying “I could not find this” depends on the model following the system prompt, and a small model may ignore it.
- Retrieval can return the wrong chunk, and the model may then answer confidently from it. Turn on `DEBUG=True` to check which chunks were retrieved.
- Embeddings are weaker on exact strings such as IDs and error codes. Real systems often add keyword search too (hybrid search).
- Search compares the question with every chunk (brute force). Fine for a small knowledge base, too slow for millions. Vector databases (see the Chroma example) solve that, but the agent does not use one.
- Splitting by blank-line sections works because the sample documents are written in sections. Other documents may need other chunking strategies.

**MCP**

- The agent **starts a program** (the utility server) on your computer, with your permissions. The servers here are harmless and read-only, but only run MCP servers you trust.
- The agent starts about a second slower, because the server starts at launch.
- There is **no fallback** in the code: if the MCP server cannot start, `mcp_client.start()` raises an error and the agent does not start.
- A server that crashes in the middle of a chat is not handled specially. The tool call fails, and the model gets an error message as text.
- On the author's Mac, `Ctrl+C` during an answer did not stop the MCP server, and a normal exit left no server running. Behaviour may differ on Windows and Linux. Pressing `Ctrl+C` **twice** while the agent is shutting down can print an error block.
- **Two copies of `rag.py`** exist (one for the agent, one inside the standalone MCP knowledge base server). Change one and not the other, and they behave differently. Both read the same vector store file.
- The standalone MCP knowledge base server needs Ollama running. If the vector store file is missing, it rebuilds it at start-up, which is slow.
- MCP servers use `logging`, and Python hides `info` notes by default, so you will not see their log notes unless you configure logging.
- FastMCP changes between versions. The MCP code was tested with `fastmcp` 4.2.6 on Python 3.14, so check the docs for your version.

<br/>

<div align="center">

### 🙌 If this helped you, a ⭐ goes a long way. Thank you!

[![YouTube](https://img.shields.io/badge/YouTube-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/@codestorywithMIK)
[![WhatsApp](https://img.shields.io/badge/WhatsApp_Channel-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)](https://whatsapp.com/channel/0029Va6kVSjICVfiVdsHgi1A)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/codestorywithmik/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/mazhar-imam-khan-95a34ab3/)

<sub>Licensed under <a href="LICENSE">MIT</a></sub>

---

## ☕ Support codestorywithMIK (No Pressure)

Education here is **100% free and always will be.** 💙
If the content helped you and you'd like to support the channel with a coffee:

**UPI:** `imammazhar4@ybl`

---

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:ec4899,100:6366f1&height=120&section=footer" width="100%"/>

</div>
