<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:6366f1,100:ec4899&height=160&section=header&text=Code%20Snippets&fontSize=48&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Small%20experiments%20behind%20the%20main%20agent&descAlignY=58&descSize=18" width="100%"/>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Local_LLM-000000?style=for-the-badge&logo=ollama&logoColor=white)
![Streaming](https://img.shields.io/badge/Feature-Streaming-ec4899?style=for-the-badge)
![Embeddings](https://img.shields.io/badge/Feature-Embeddings-6366f1?style=for-the-badge)
![RAG](https://img.shields.io/badge/Feature-RAG-22c55e?style=for-the-badge)
![ChromaDB](https://img.shields.io/badge/Feature-Vector_DB-f59e0b?style=for-the-badge)
![MCP](https://img.shields.io/badge/Feature-MCP-0ea5e9?style=for-the-badge)

</div>

<br/>

## 🧪 What is this folder?

These are **small, standalone snippets**, one for each idea we built step by step before (or around) the main agent code (`simple_ai_assistant.py`, `tools.py`, `rag.py` and friends).

Each snippet isolates **one idea** so you can run it, break it and understand it *before* seeing it inside the full agent. Think of this folder as the lab, and the root of the repo as the finished product. 🔬➡️🚀

> 🎬 Part of the **Advanced AI** series on [codestorywithMIK](https://www.youtube.com/@codestorywithMIK).

<br/>

## 📂 Snippets

| File | Feature | What you learn |
|---|---|---|
| 📝 [`stream_test.py`](./stream_test.py) | **Streaming `message.content`** | Print the model's answer token by token as it is generated, instead of waiting for the full reply |
| 🔧 [`stream_tools_test.py`](./stream_tools_test.py) | **Streaming `tool_calls`** | Handle tool requests that arrive in small pieces while streaming, and put them together before running the tool |
| 🧬 [`embedding_test.py`](./embedding_test.py) | **Embeddings** | Turn text into a list of numbers (a vector) using an embedding model, and see that each text gets a vector of the same length |
| 🔍 [`semantic_search_test.py`](./semantic_search_test.py) | **Cosine similarity** | Compare texts by meaning. "Python is a programming language" scores much closer to another Python sentence than to one about apples |
| 📚 [`doc_search.py`](./doc_search.py) | **Search over documents** | Load the files in `knowledge_base/`, create **one embedding per document**, and rank documents for a question with `top_k`. It also exposes the problems of this first version: blurry vectors, re-embedding on every start and too much text |
| ✂️ [`chunk_search.py`](./chunk_search.py) | **Chunking and a saved vector store** | Split each document into chunks (one section = one chunk, with `source` and `chunk_id`), embed them once, save everything to `vector_store.json`, and load it on the next start |
| 🗄️ [`chroma_simple.py`](./chroma_simple.py) | **Vector database with ChromaDB** | Replace the hand-made `vector_store.json` and the manual cosine code with a real vector database. Store chunks (`ids`, `documents`, `embeddings`) in a persistent **Chroma collection** with cosine distance, use `upsert` so re-runs never create duplicates, and fetch the closest chunk for a question with `query(n_results=...)` |
| 🔌 [`mcp_client_test.py`](./mcp_client_test.py) | **MCP test client** | Connect to one MCP server from `mcp_servers/`, list its tools, and call each one. The client **starts the server for you** as a helper program (a subprocess) and talks to it over stdio, so you never run the server by hand. You also meet `async`/`await`, `list_tools()`, `call_tool()` and a small helper that pulls the text out of a tool result |
| 📋 [`logging_test.py`](./logging_test.py) | **Python logging basics** | Write an `info` note and a `warning` note through a logger. By default only the warning appears, because Python hides `info` notes until logging is configured. MCP servers that talk over stdio use a logger like this instead of `print` |

<br/>

## 🧩 How they connect to the main agent

**Streaming:**

```mermaid
flowchart LR
    S1[stream_test.py: stream text] --> A
    S2[stream_tools_test.py: stream tool calls] --> A
    A[simple_ai_assistant.py: full agent with streaming and tools]
```

**RAG:**

```mermaid
flowchart LR
    E1[embedding_test.py: text to vector] --> E2[semantic_search_test.py: compare by meaning]
    E2 --> D[doc_search.py: one vector per document]
    D --> C[chunk_search.py: chunks and saved vector store]
    C --> R[rag.py and the search_knowledge_base tool in the main agent]
    C --> V[chroma_simple.py: same idea with a vector database]
```

**MCP:**

```mermaid
flowchart LR
    T[tools.py: the tools the agent runs] --> S
    S[mcp_servers: the same tools as MCP servers] --> M
    M[mcp_client_test.py: starts a server, lists and calls its tools]
```

Learn each piece alone first, then see how they combine in the real agent. The code in `rag.py` was **copied from these snippets**, so nothing in the main agent imports from this folder. The MCP knowledge base server in `mcp_servers/knowledgeBase/` carries a **second copy** of `rag.py`, so that the server does not depend on the agent's files.

> 🗄️ `chroma_simple.py` is the next step after `chunk_search.py`. The idea is the same (chunks, embeddings, top matches), but ChromaDB now handles **storage, similarity search and persistence** for you.

> 🔌 `mcp_client_test.py` tests the servers on their own. The main agent does **not** use the MCP servers yet.

<br/>

## ⚡ How to run

Set up the project first by following the **Quick start** in the [main README](../README.md): Ollama running, model pulled, virtual environment active, `.env` created.

Then, from the **project root** (the folder that contains `.env`):

```bash
python3 code_snippets/stream_test.py
python3 code_snippets/stream_tools_test.py
python3 code_snippets/embedding_test.py
python3 code_snippets/semantic_search_test.py
python3 code_snippets/doc_search.py
python3 code_snippets/chunk_search.py
python3 code_snippets/chroma_simple.py
python3 code_snippets/mcp_client_test.py
python3 code_snippets/logging_test.py
```

> 📌 **Always run from the project root.** The folder and file names in `.env` (like `knowledge_base`), and the server paths inside `mcp_client_test.py`, are relative, so they only work from there.

> 🧬 **Extra setup for the embedding snippets:**
> 1. Pull an embedding model: `ollama pull nomic-embed-text`.
> 2. Add `EMBED_MODEL=nomic-embed-text` to your `.env` (same rules as the other settings: no spaces around `=`, no quotes).
> 3. Install NumPy if it is not already installed: `pip install numpy` (and add it to `requirements.txt`).

> 📚 **Extra setup for `doc_search.py` and `chunk_search.py`:**
> 1. Create a `knowledge_base/` folder in the project root with your `.txt` documents. Put a **blank line** between sections, because `chunk_search.py` splits on blank lines.
> 2. Add these to your `.env`:
>    ```env
>    KB_FOLDER=knowledge_base
>    VECTOR_STORE_FILE=knowledge_base/vector_store.json
>    ```
> 3. `doc_search.py` embeds the documents on **every run**. `chunk_search.py` embeds once, saves `vector_store.json`, and loads it on later runs.

> 🗄️ **Extra setup for `chroma_simple.py`:**
> 1. Install ChromaDB: `pip install chromadb`. It is optional, and it is **not** in `requirements.txt`, because the agent does not use it.
> 2. Make sure `BASE_URL`, `API_KEY` and `EMBED_MODEL` are set in your `.env` (the same values the other embedding snippets use).
> 3. No `knowledge_base/` folder is needed. The chunks are written directly inside the script, so you can focus on how Chroma works.
> 4. On the first run, Chroma creates a `chromadbStorage/` folder in the project root. That folder is the database.

> 🔌 **Extra setup for `mcp_client_test.py`:**
> 1. Install FastMCP: `pip install fastmcp`. It is **not** in `requirements.txt`, because the agent does not use it yet. The examples were tested with version 4.2.6.
> 2. The servers must exist in `mcp_servers/` (see the main README).
> 3. **You never start a server yourself.** The client starts it. Running a server by hand just makes it wait for a client.
> 4. Open `mcp_client_test.py` and set the two lines at the top:
>
>    | To test | `SERVER_FILE` | `SAMPLE_INPUTS` |
>    |---|---|---|
>    | Utility server | `"mcp_servers/utilityServer.py"` | `{}` |
>    | Weather server | `"mcp_servers/weatherServer.py"` | `{"get_city_weather": {"city": "Delhi"}}` |
>    | Knowledge base server | `"mcp_servers/knowledgeBase/knowledgeBaseServer.py"` | `{"search_knowledge_base": {"query": "How many weeks of maternity leave do I get?"}}` |
>
> 5. The weather server needs **internet**. The knowledge base server needs **Ollama running** and the vector store from the main agent.

<br/>

## 💡 Tips

- Read the snippet first, run it second, then compare it with the matching part of the main agent.
- Change one thing at a time (the prompt, the model, the question) and watch what changes in the output.
- Small local models can be unpredictable with tools. If a snippet behaves oddly, try a larger model.
- `EMBED_MODEL` must be an **embedding** model, not a chat model like `qwen3:4b`. Cosine similarity close to `1` means similar meaning, and close to `0` means unrelated. Compare scores to each other, because there is no universal "good" score.
- **Stale vector store:** if you edit a document or change `EMBED_MODEL`, delete `knowledge_base/vector_store.json` and run again. The old file is loaded otherwise.
- The first run of `chunk_search.py` is slow, because it embeds every chunk. Later runs load the saved file instantly.
- Try the same question in `doc_search.py` and `chunk_search.py`, and compare the scores and the size of the text returned.
- **ChromaDB `upsert`:** it updates a record if the `id` already exists and inserts it if not, so running `chroma_simple.py` many times will not create duplicates.
- **Stale Chroma data:** if you change `EMBED_MODEL`, delete the `chromadbStorage/` folder and run again. Vectors from different embedding models cannot be compared, and the old ones stay in the database otherwise.
- **Cosine space:** the collection is created with `"space": "cosine"`, so Chroma returns *distances* (smaller = closer), not similarity scores. Add `include=["documents", "distances"]` to `query()` to print them and compare with `semantic_search_test.py`.
- `query()` returns a **list of lists**, one inner list per query embedding. That is why the script prints `results["documents"][0]`.
- Try `n_results=2` with the question *"How long is maternity leave?"* and notice that the medical policy chunk shows up too. Related topics land close together in vector space.
- Add `chromadbStorage/` to your `.gitignore`, because it is generated data and should not be committed.

**MCP test client**

- **Read the `Inputs` line** the client prints for each tool. It is built from the function's **type hints**. `city: str` gives `{'type': 'string'}`, and a missing hint gives an empty `{}`. The `required` list names the inputs the tool cannot run without.
- **A call with a missing required input is refused.** Try calling the weather tool with no `city`. The client raises a `ToolError`. With `raise_on_error=False` you get a result marked `is_error` instead, and the message is just text.
- **Pass a `Path`, not a plain string, to `Client(...)`.** With `fastmcp` 4.2.6, a plain string prints a deprecation warning. Libraries change between versions, so read warnings.
- **A tool result is an object, not a string.** The text lives inside `result.content`, so the script has a small `result_to_text` helper.
- **A server run by hand just waits.** It is waiting for a client. Press `Ctrl+C` to stop it, and expect to press it a few times, and to see a long error block. That is Python being interrupted while waiting, not a bug in the server.
- **Never `print()` in a server that talks over stdio.** `stdout` carries the protocol replies, and `print` writes there. [MCP's own guide](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server) says to keep it out entirely. Use a logger, which writes to `stderr`.
- **`info` notes are hidden by default.** `logging_test.py` shows it: the `info` note is dropped and the `warning` note appears.
- **Every run starts the server again**, which takes a moment. The knowledge base server takes longest, because it loads the vector store.

<br/>

<div align="center">

### ⭐ If these snippets helped you, a star on the repo goes a long way!

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:ec4899,100:6366f1&height=100&section=footer" width="100%"/>

</div>
