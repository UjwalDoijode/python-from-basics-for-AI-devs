# ============================================================
# decorators.py
# ------------------------------------------------------------
# Decorators are Python's way of wrapping a function to add
# behavior without modifying the function itself.
# You see them EVERYWHERE in Python:
#   @app.get("/")        ← FastAPI routing
#   @staticmethod        ← class utilities
#   @property            ← computed attributes
#   @torch.no_grad()     ← PyTorch inference mode
# Understanding decorators makes all of these patterns click.
# ============================================================

import time
import functools
from typing import Callable


# ============================================================
# HOW DECORATORS WORK — STEP BY STEP
# ============================================================

# Step 1: A decorator is just a FUNCTION that takes a function and returns a function.
# This is the decorator WITHOUT the @ syntax so you can see what's happening.
def simple_logger(func: Callable) -> Callable:
    """A decorator that logs when a function is called."""

    # functools.wraps preserves the original function's name and docstring
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling: {func.__name__}")
        result = func(*args, **kwargs)   # Call the original function
        print(f"Done: {func.__name__}")
        return result

    return wrapper   # Return the wrapper — it REPLACES the original function


def add(a: int, b: int) -> int:
    return a + b

# Without @ syntax — manually apply the decorator
add_with_logging = simple_logger(add)
result = add_with_logging(3, 4)
print(f"Result: {result}\n")


# Step 2: The @ syntax is just shorthand for the above.
# @simple_logger is exactly the same as: greet = simple_logger(greet)
@simple_logger
def greet(name: str) -> str:
    return f"Hello, {name}!"

print(greet("Alice"))


# ============================================================
# PRACTICAL DECORATORS FOR AI WORK
# ============================================================

# --- Timing decorator — measure how long a function takes ---
# Very useful when benchmarking model inference time or API latency.
def timer(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"⏱ {func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper


@timer
def simulate_model_inference(prompt: str) -> str:
    time.sleep(0.1)   # Simulate API latency
    return f"Response to: {prompt}"

response = simulate_model_inference("What is AI?")
print(f"Got: {response}\n")


# --- Retry decorator — retry on failure (essential for API calls) ---
# AI APIs can fail with rate limits or timeouts.
# This decorator automatically retries the function.
def retry(max_attempts: int = 3, delay: float = 1.0):
    """
    Decorator FACTORY — returns a decorator.
    We need this pattern when the decorator itself needs arguments.
    Usage: @retry(max_attempts=3)
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_error = None
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_error = e
                    print(f"  Attempt {attempt}/{max_attempts} failed: {e}")
                    if attempt < max_attempts:
                        time.sleep(delay)
            raise last_error   # Re-raise after all attempts exhausted
        return wrapper
    return decorator


# Simulate an unreliable API call
call_count = 0

@retry(max_attempts=3, delay=0.1)
def unreliable_api_call() -> str:
    global call_count
    call_count += 1
    if call_count < 3:
        raise ConnectionError("API rate limit hit")   # Fail first 2 times
    return "Success!"

try:
    result = unreliable_api_call()
    print(f"API result: {result}\n")
except Exception as e:
    print(f"All retries failed: {e}\n")


# --- Cache decorator — store results to avoid recomputing ---
# Python's built-in functools.lru_cache does this for you.
# Useful for caching expensive embedding computations.
from functools import lru_cache

@lru_cache(maxsize=128)   # Cache up to 128 unique results
def compute_embedding(text: str) -> tuple:
    """
    Simulate computing a text embedding.
    With lru_cache, identical inputs return the cached result instantly
    instead of recomputing — critical for performance in AI pipelines.
    """
    print(f"  [Computing embedding for: '{text}']")
    # In reality, this would call a model — here we fake a vector
    return tuple(len(c) for c in text.split())

print("First call (computed):")
emb1 = compute_embedding("hello world")
print(f"  Embedding: {emb1}")

print("Second call (cached — no recompute):")
emb2 = compute_embedding("hello world")
print(f"  Embedding: {emb2}")

print(f"\nCache info: {compute_embedding.cache_info()}")


# ============================================================
# STACKING DECORATORS
# ============================================================

# Multiple decorators can be stacked.
# They apply BOTTOM UP — @timer runs inside @simple_logger's wrapper.
@simple_logger
@timer
def fetch_data(url: str) -> str:
    time.sleep(0.05)
    return f"Data from {url}"

print("\nStacked decorators:")
fetch_data("https://api.example.com/data")
