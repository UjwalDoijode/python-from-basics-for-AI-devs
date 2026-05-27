# 06 — FastAPI

FastAPI is a modern Python web framework for building APIs. It's the go-to choice
for serving AI models and building AI-powered backends. It's used in production
at companies like Microsoft, Uber, and Netflix.

## Why FastAPI for AI?

- **Automatic docs** — Go to `/docs` and you get an interactive Swagger UI with zero config
- **Type-safe** — Pydantic models validate all inputs/outputs automatically
- **Async support** — Non-blocking I/O perfect for AI API calls
- **Fast** — One of the fastest Python frameworks (comparable to Node.js)

## Files

| File | What It Covers |
|---|---|
| `01_hello_fastapi.py` | Your first API — routes, responses, running the server |
| `02_request_models.py` | Pydantic models for request/response validation |
| `03_path_query_params.py` | Path parameters, query parameters, headers |
| `04_ai_endpoint.py` | Full AI-powered endpoint calling Claude |
| `05_testing_api.py` | How to test your FastAPI endpoints |

## Running the Server

```bash
# Run a specific file
uvicorn 06_fastapi.01_hello_fastapi:app --reload --port 8000

# OR from inside the 06_fastapi folder
cd 06_fastapi
uvicorn 01_hello_fastapi:app --reload --port 8000
```

- `--reload` — auto-restarts when you save a file (development mode)
- `--port 8000` — run on port 8000

## Viewing the API Docs

After running, open your browser:
- **Swagger UI**: http://localhost:8000/docs — interactive, try endpoints from browser
- **ReDoc**: http://localhost:8000/redoc — cleaner documentation view

## Testing with curl

```bash
# GET request
curl http://localhost:8000/

# POST with JSON body
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is Python?", "temperature": 0.7}'
```
