# 04 — File I/O & Exception Handling

Real AI workflows involve reading datasets, writing results, handling API errors,
and loading config files. This section covers all the practical file/error handling
patterns you'll use constantly.

## Files

| File | What It Covers |
|---|---|
| `file_io.py` | Reading/writing text, JSON, CSV files |
| `exceptions.py` | try/except, custom exceptions, context managers |
| `env_and_config.py` | Loading `.env` files, config patterns for AI apps |

## Why This Matters for AI

- **JSON** is the format of every AI API request and response
- **CSV** is the most common format for ML training datasets
- **Exception handling** is critical — AI APIs fail, rate-limit, and timeout
- **`.env` files** are how you safely store API keys (never hardcode them!)
