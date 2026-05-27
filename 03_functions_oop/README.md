# 03 — Functions & Object-Oriented Programming

Python functions are first-class citizens — they can be passed as arguments,
returned from other functions, and stored in variables. This is essential for
understanding how ML frameworks like PyTorch and how AI SDKs are structured.

## Files

| File | What It Covers |
|---|---|
| `functions.py` | Default args, `*args`, `**kwargs`, lambdas, type hints |
| `classes_oop.py` | Classes, inheritance, `__init__`, `@property`, `@staticmethod` |
| `decorators.py` | How decorators work — the foundation of FastAPI's `@app.get()` |

## Why This Matters for AI

- **`**kwargs`** is how AI SDK functions accept flexible parameters (`model=`, `temperature=`)
- **Decorators** are how FastAPI routes work — `@app.get("/")`, `@app.post("/predict")`
- **Classes** are how you structure ML pipelines, data loaders, and model wrappers
- **Type hints + Pydantic** (which uses class syntax) is how FastAPI validates data
