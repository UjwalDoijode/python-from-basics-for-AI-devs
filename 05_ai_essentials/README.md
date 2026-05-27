# 05 — AI Essentials

This is where Python connects to AI. These files cover the tools and patterns
you'll use every single day as an AI engineer.

## Files

| File | What It Covers |
|---|---|
| `numpy_basics.py` | Arrays, math operations, the foundation of all ML |
| `pandas_basics.py` | DataFrames, loading CSVs, data exploration |
| `calling_ai_apis.py` | Calling Anthropic/OpenAI APIs, streaming, chat history |

## Why Each Tool Matters

### NumPy
Every ML framework (PyTorch, TensorFlow, scikit-learn) uses NumPy arrays internally.
Understanding arrays, shapes, and vectorized operations is non-negotiable for AI work.

### Pandas
Real datasets come in CSVs, Excel files, and databases. Pandas lets you load, clean,
filter, and explore data before feeding it to a model.

### AI APIs
You don't need to build models from scratch. Calling production LLMs via API
(Anthropic Claude, OpenAI GPT) is how most AI features get built today.

## Setup

Create a `.env` file in this folder (or the root):

```
ANTHROPIC_API_KEY=your-key-here
OPENAI_API_KEY=your-key-here
```

Install dependencies:
```bash
pip install numpy pandas anthropic openai python-dotenv
```
