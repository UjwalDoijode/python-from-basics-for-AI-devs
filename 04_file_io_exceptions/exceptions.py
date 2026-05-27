# ============================================================
# exceptions.py
# ------------------------------------------------------------
# Exception handling in Python uses try/except (not try/catch).
# Good error handling is CRITICAL in AI apps because:
#   - API calls can fail (rate limits, timeouts, server errors)
#   - User inputs can be invalid
#   - Models can return unexpected output formats
# ============================================================


# ============================================================
# BASIC TRY / EXCEPT
# ============================================================

# --- Simple exception handling ---
# Python's 'except' is the equivalent of 'catch' in Java/JS/C#.
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")

# --- Multiple except blocks (catch specific errors) ---
# Always catch the most SPECIFIC exception first.
def safe_parse_int(value: str) -> int | None:
    try:
        return int(value)
    except ValueError:
        print(f"'{value}' is not a valid integer")
        return None
    except TypeError:
        print(f"Expected a string, got {type(value)}")
        return None

print(safe_parse_int("42"))    # 42
print(safe_parse_int("abc"))   # None
print(safe_parse_int(None))    # None


# --- else and finally ---
# else runs if NO exception occurred — different from other languages
# finally ALWAYS runs — used for cleanup (closing files, releasing resources)
def read_config(filepath: str) -> dict:
    try:
        with open(filepath, "r") as f:
            import json
            data = json.load(f)
    except FileNotFoundError:
        print(f"Config file not found: {filepath}")
        return {}
    except json.JSONDecodeError as e:
        print(f"Invalid JSON in {filepath}: {e}")
        return {}
    else:
        # Only runs if no exception was raised
        print(f"Config loaded successfully from {filepath}")
        return data
    finally:
        # Always runs — good for logging
        print(f"Attempted to read: {filepath}")

config = read_config("/nonexistent/config.json")


# --- Catching exceptions and accessing the error object ---
# Use 'as e' to get the exception object and read its message
def call_api(url: str) -> str:
    try:
        # Simulate an API error
        raise ConnectionError(f"Failed to connect to {url}: timeout after 30s")
    except ConnectionError as e:
        print(f"Connection error: {e}")
        raise   # Re-raise — lets the caller also handle it if needed

try:
    call_api("https://api.example.com")
except ConnectionError:
    print("Caught re-raised error in outer scope\n")


# ============================================================
# CUSTOM EXCEPTIONS
# ============================================================

# Create custom exceptions by inheriting from Exception.
# This makes your errors more descriptive and catchable specifically.
class AIAPIError(Exception):
    """Base exception for AI API errors."""
    def __init__(self, message: str, status_code: int = None):
        super().__init__(message)
        self.status_code = status_code

class RateLimitError(AIAPIError):
    """Raised when the API rate limit is exceeded."""
    pass

class TokenLimitError(AIAPIError):
    """Raised when the prompt exceeds the model's token limit."""
    pass

class InvalidModelError(AIAPIError):
    """Raised when an unknown model name is provided."""
    pass


# Using custom exceptions
def validate_request(model: str, prompt: str, max_tokens: int):
    valid_models = ["claude-3-sonnet", "gpt-4", "gemini-pro"]

    if model not in valid_models:
        raise InvalidModelError(
            f"Unknown model: '{model}'. Valid options: {valid_models}",
            status_code=400
        )

    if len(prompt) > 10000:
        raise TokenLimitError(
            f"Prompt too long: {len(prompt)} chars. Maximum: 10000",
            status_code=413
        )

    if max_tokens > 4096:
        raise AIAPIError(
            f"max_tokens={max_tokens} exceeds limit of 4096",
            status_code=400
        )


# Catching custom exceptions
test_cases = [
    ("bad-model", "Hello", 100),
    ("claude-3-sonnet", "A" * 20000, 100),
    ("claude-3-sonnet", "Valid prompt", 100),
]

for model, prompt, tokens in test_cases:
    try:
        validate_request(model, prompt, tokens)
        print(f"✓ Request valid: model={model}")
    except InvalidModelError as e:
        print(f"✗ Invalid model: {e}")
    except TokenLimitError as e:
        print(f"✗ Token limit: {e} (code: {e.status_code})")
    except AIAPIError as e:
        print(f"✗ API error: {e}")


# ============================================================
# CONTEXT MANAGERS (the 'with' statement)
# ============================================================

# The 'with' statement uses context managers to automatically
# handle setup and teardown. 'open()' is the most common example.
# You can create your own using a class with __enter__ and __exit__.

class APISession:
    """
    A context manager that simulates an API session.
    __enter__ runs when entering the 'with' block.
    __exit__ runs when leaving — even if an exception occurred.
    """

    def __init__(self, api_key: str):
        self.api_key = api_key
        self.session_id = None

    def __enter__(self):
        print(f"\nOpening API session...")
        self.session_id = "sess_abc123"
        return self   # This is what gets assigned to the 'as' variable

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Closing API session {self.session_id}")
        self.session_id = None
        # Return False (or None) to propagate exceptions
        # Return True to suppress them
        return False

    def send(self, message: str) -> str:
        if not self.session_id:
            raise RuntimeError("Session is not open")
        return f"[{self.session_id}] Response to: {message}"


# Using the context manager
with APISession(api_key="sk-test-123") as session:
    response = session.send("What is machine learning?")
    print(f"Response: {response}")
# Session is automatically closed here, even if an error occurred
