# AI Blog Generator

AI Blog Generator is a FastAPI + LangGraph application that generates a blog title and blog content from a topic. It uses Groq through LangChain for LLM inference and exposes the workflow through a simple REST API.

## Features

- Generate a blog title from a topic
- Generate blog content from the same topic
- Orchestrate the workflow with LangGraph
- Serve the workflow through FastAPI
- Load API keys with `.env`

## Tech Stack

- Python
- FastAPI
- Uvicorn
- LangChain
- LangGraph
- Groq
- Pydantic
- python-dotenv

## Project Structure

```text
AI_Blog_Generator/
|-- app.py
|-- langgraph.json
|-- pyproject.toml
|-- requirements.txt
|-- request.json
`-- src/
    |-- graphs/
    |   `-- graph_builder.py
    |-- llms/
    |   `-- groq_llm.py
    |-- nodes/
    |   `-- blog_node.py
    `-- states/
        `-- blogstate.py
```

## How It Works

### API Layer

The FastAPI app is defined in `app.py` and exposes:

- `POST /blogs`

It accepts a JSON payload like:

```json
{
  "topic": "Agentic AI"
}
```

### LLM Layer

The Groq model setup lives in `src/llms/groq_llm.py`.

It:

- loads environment variables with `load_dotenv()`
- checks that `GROQ_API_KEY` exists
- returns a `ChatGroq` model instance

### Graph Layer

The workflow is defined in `src/graphs/graph_builder.py`.

Current flow:

```text
START -> title_creation -> content_generator -> END
```

### Node Layer

The blog-generation logic lives in `src/nodes/blog_node.py`.

- `title_creation(state)` generates the blog title
- `content_generator(state)` generates the blog body

### State Layer

The workflow state is defined in `src/states/blogstate.py`.

## Setup

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd AI_Blog_Generator
```

### 2. Create and Activate a Virtual Environment

PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Command Prompt:

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

### 3. Install Dependencies

Using `uv`:

```bash
uv sync
```

Or using `pip`:

```bash
pip install -r requirements.txt
pip install python-dotenv
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
LANGCHAIN_API_KEY=your_langchain_api_key
```

Notes:

- `GROQ_API_KEY` is required for Groq model access
- `LANGCHAIN_API_KEY` is used in `app.py`
- never commit real API keys to GitHub

## Run the App

```bash
python app.py
```

The app runs locally on:

```text
http://127.0.0.1:8000
```

## API Usage

### Endpoint

```http
POST /blogs
```

### Local URL

```text
http://127.0.0.1:8000/blogs
```

### Request Body

```json
{
  "topic": "Agentic AI"
}
```

### Postman

1. Set method to `POST`
2. Use URL `http://127.0.0.1:8000/blogs`
3. Choose `Body -> raw -> JSON`
4. Send:

```json
{
  "topic": "Agentic AI"
}
```

### cURL

```bash
curl -X POST "http://127.0.0.1:8000/blogs" \
  -H "Content-Type: application/json" \
  -d "{\"topic\":\"Agentic AI\"}"
```

You can also keep sample input in `request.json`.

## LangGraph Studio

This repository includes `langgraph.json` for LangGraph Studio integration.

Graph name:

- `blog_generator_agent`

## Main Dependencies

- `fastapi`
- `langchain`
- `langchain-community`
- `langchain-core`
- `langchain-groq`
- `langgraph`
- `langgraph-cli[inmem]`
- `python-dotenv`
- `uvicorn`
- `watchdog`

## Common Issues

### Wrong Python Interpreter

If VS Code shows unresolved imports, make sure it is using the Python interpreter inside:

```text
.venv/Scripts/python.exe
```

### 500 Internal Server Error

If the API returns 500:

- check the terminal running FastAPI
- inspect the Python traceback
- verify `.env` values are loaded
- confirm the graph state shape matches the node return values

### Environment Variables Not Loading

Make sure:

- `.env` is in the project root
- `load_dotenv()` is called
- variable names match exactly

## Next Improvements

- add request/response models for the API
- make the graph state schema fully consistent
- add automated tests
- improve error handling
- support more blog-generation workflows
