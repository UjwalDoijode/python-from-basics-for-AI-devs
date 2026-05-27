# 🐍 Python for Developers — A Practical Guide with AI Focus

Welcome! This repository is designed for **developers who already know at least one programming language** and want to pick up Python quickly — with a special focus on how Python is used in **AI and Machine Learning**.

---

## 📁 Repository Structure

```
python-for-devs/
│
├── 01_basics/               → Python syntax, variables, types, loops, conditionals
├── 02_data_structures/      → Lists, tuples, dicts, sets — Python's power tools
├── 03_functions_oop/        → Functions, classes, decorators, type hints
├── 04_file_io_exceptions/   → Reading files, handling errors, working with JSON/CSV
├── 05_ai_essentials/        → NumPy, Pandas, calling AI APIs (OpenAI/Anthropic)
└── 06_fastapi/              → Build and serve REST APIs with FastAPI
```

Each folder has its own `README.md` explaining **what it covers and why it matters**.

---

## 🚀 Getting Started

### 1. Install Python
Download from [python.org](https://www.python.org/downloads/) — use Python **3.10+**.

```bash
python --version   # Should show 3.10 or higher
```

### 2. Create a Virtual Environment
A virtual environment keeps your project dependencies isolated. Think of it like a sandbox.

```bash
# Create the environment
python -m venv venv

# Activate it (Mac/Linux)
source venv/bin/activate

# Activate it (Windows)
venv\Scripts\activate

# Your terminal prompt should now show (venv)
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Any File

```bash
python 01_basics/variables_and_types.py
```

---

## 🧠 Philosophy

- **You already know how to code.** These files skip "what is a variable" lectures and instead focus on *Python-specific* ways of doing things.
- **Comments explain the WHY**, not just the what. Every code block has a comment above it explaining why Python does it this way.
- **AI is the goal.** Each section builds toward using Python for AI/ML tasks.

---

## 📦 Requirements

All dependencies are listed in `requirements.txt`. Key packages:

| Package | Purpose |
|---|---|
| `numpy` | Fast numerical computation (used everywhere in AI) |
| `pandas` | Data manipulation and analysis |
| `requests` | HTTP calls (for AI APIs) |
| `anthropic` | Anthropic Claude AI SDK |
| `openai` | OpenAI API SDK |
| `fastapi` | Modern API framework |
| `uvicorn` | ASGI server to run FastAPI |
| `pydantic` | Data validation (used heavily in FastAPI) |

---

## 💡 Tip for Developers from Other Languages

| If you know... | Watch out for... |
|---|---|
| JavaScript | Python uses indentation (not `{}`) to define blocks |
| Java / C# | Python is dynamically typed — no `int x = 5`, just `x = 5` |
| C / C++ | No pointers, no manual memory management |
| Ruby | `self` works similarly; list comprehensions are like Ruby's `.map` |
| Go | Python is interpreted, not compiled — slower but far more flexible for AI |

---

Happy learning! 🎉
