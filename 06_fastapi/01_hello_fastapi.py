# ============================================================
# 01_hello_fastapi.py
# ------------------------------------------------------------
# Your first FastAPI application.
# FastAPI uses decorators (@app.get, @app.post) to define routes.
# This is similar to Express.js in Node or Spring Boot in Java.
#
# Run this file:
#   uvicorn 06_fastapi.01_hello_fastapi:app --reload --port 8000
#
# Then visit:
#   http://localhost:8000/        ← Your first endpoint
#   http://localhost:8000/docs    ← Auto-generated Swagger UI
# ============================================================

from fastapi import FastAPI
from datetime import datetime


# --- Create the FastAPI app instance ---
# This is your application — all routes are registered on it.
# The title and description appear in your /docs page automatically.
app = FastAPI(
    title="Python Learning API",
    description="A beginner FastAPI application demonstrating core concepts.",
    version="1.0.0"
)


# ============================================================
# ROUTES
# ============================================================

# --- GET / ---
# The decorator @app.get("/") registers this function as the handler
# for HTTP GET requests to the "/" path.
# The function returns a dict which FastAPI AUTOMATICALLY converts to JSON.
# No need for res.json() like in Express!
@app.get("/")
def read_root():
    """
    Root endpoint — the entry point of the API.
    Returns a welcome message with current timestamp.
    """
    return {
        "message": "Welcome to the Python Learning API!",
        "timestamp": datetime.now().isoformat(),
        "docs": "/docs"
    }


# --- GET /health ---
# Health check endpoint — every production API should have this.
# Load balancers and monitoring tools ping this to check if the server is alive.
@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "python-learning-api"}


# --- GET /about ---
# A simple informational endpoint
@app.get("/about")
def about():
    return {
        "name": "Python Learning API",
        "version": "1.0.0",
        "built_with": "FastAPI",
        "purpose": "Teaching Python and AI concepts"
    }


# --- GET /greet/{name} ---
# Path parameter — the {name} in the URL is passed as a function argument.
# FastAPI automatically extracts it and passes it to your function.
# Equivalent to app.get('/greet/:name') in Express.js
@app.get("/greet/{name}")
def greet_user(name: str):
    """
    Greets a user by name.
    The {name} in the path becomes the 'name' parameter.
    """
    return {
        "message": f"Hello, {name}!",
        "name": name,
        "length": len(name)
    }


# --- POST /echo ---
# POST endpoints receive a request body.
# Here we accept a simple dict and echo it back.
# (In the next file, we'll use proper Pydantic models for validation)
@app.post("/echo")
def echo(data: dict):
    """
    Echoes back whatever JSON body you send.
    Useful for testing that your requests are formatted correctly.
    """
    return {
        "echo": data,
        "received_keys": list(data.keys()),
        "timestamp": datetime.now().isoformat()
    }


# ============================================================
# HOW TO RUN
# ============================================================
# From the project root:
#   uvicorn 06_fastapi.01_hello_fastapi:app --reload --port 8000
#
# From inside the 06_fastapi directory:
#   uvicorn 01_hello_fastapi:app --reload --port 8000
#
# You can also run directly with Python (useful for debugging):
if __name__ == "__main__":
    import uvicorn
    # This starts the server when you run: python 01_hello_fastapi.py
    uvicorn.run("01_hello_fastapi:app", host="0.0.0.0", port=8000, reload=True)
