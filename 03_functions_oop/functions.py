# ============================================================
# functions.py
# ------------------------------------------------------------
# Python functions are FIRST-CLASS objects — they can be
# passed around, stored in variables, and returned from other
# functions. This is the foundation of decorators, callbacks,
# and the functional patterns used in ML frameworks.
# ============================================================

from typing import Callable, Optional


# ============================================================
# FUNCTION BASICS
# ============================================================

# --- Simple function with type hints ---
# Type hints (after ':' and '->') are optional but strongly recommended.
# They don't enforce types at runtime but help IDEs and humans understand code.
def greet(name: str) -> str:
    """
    Returns a greeting message.

    The triple-quote string below a function definition is a 'docstring'.
    It documents what the function does. Access it with help(greet).
    """
    return f"Hello, {name}!"

print(greet("Alice"))


# --- Default parameter values ---
# Parameters can have defaults so callers don't have to provide them.
# This is how AI SDK functions work: client.messages.create(model=..., temperature=0.7)
def generate_prompt(
    topic: str,
    style: str = "formal",
    max_length: int = 200
) -> str:
    return f"Write a {style} paragraph about {topic} in under {max_length} words."

# All three calls are valid
print(generate_prompt("Python"))
print(generate_prompt("Python", "casual"))
print(generate_prompt("Python", max_length=100))   # Skip middle arg by naming it


# --- *args — accept any number of positional arguments ---
# *args collects extra positional arguments into a TUPLE.
# The name 'args' is just a convention — the * is what matters.
def calculate_average(*numbers: float) -> float:
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)

print(f"\nAverage: {calculate_average(10, 20, 30, 40)}")     # 25.0
print(f"Average: {calculate_average(5, 15)}")                 # 10.0


# --- **kwargs — accept any number of keyword arguments ---
# **kwargs collects extra keyword arguments into a DICT.
# This is how flexible APIs like AI SDKs are built.
def create_api_request(prompt: str, **kwargs) -> dict:
    """
    Build an API request dict.
    Any extra keyword arguments become part of the request parameters.
    This mirrors how SDKs like OpenAI/Anthropic handle optional params.
    """
    request = {
        "prompt": prompt,
        "model": "default-model",   # Default
    }
    # Update with any extra kwargs provided by the caller
    request.update(kwargs)
    return request

request = create_api_request(
    "Tell me about Python",
    model="claude-3-sonnet",
    temperature=0.7,
    max_tokens=500
)
print(f"\nAPI request: {request}")


# ============================================================
# FIRST-CLASS FUNCTIONS
# ============================================================

# --- Functions can be assigned to variables ---
def double(x: int) -> int:
    return x * 2

# Assign the function to another variable (no parentheses — we're not calling it)
transform = double
print(f"\ntransform(5) = {transform(5)}")   # 10


# --- Functions can be passed as arguments ---
# This pattern is used in ML for custom loss functions, callbacks, etc.
def apply_to_list(items: list, func: Callable) -> list:
    return [func(item) for item in items]

numbers = [1, 2, 3, 4, 5]
doubled = apply_to_list(numbers, double)
print(f"Doubled: {doubled}")


# --- Lambda functions — anonymous one-liners ---
# Lambdas are small throwaway functions. Use for simple operations.
# Don't use lambdas for complex logic — use a real def instead.
square = lambda x: x ** 2
add = lambda x, y: x + y

print(f"\nSquare of 7: {square(7)}")
print(f"3 + 4 = {add(3, 4)}")

# Common use: sorting with a custom key
students = [{"name": "Alice", "score": 85}, {"name": "Bob", "score": 92}, {"name": "Charlie", "score": 78}]
sorted_students = sorted(students, key=lambda s: s["score"], reverse=True)
for s in sorted_students:
    print(f"  {s['name']}: {s['score']}")


# --- Optional type hints ---
# Use Optional[T] when a parameter can be None (very common in AI code)
def find_model(model_name: str, version: Optional[int] = None) -> str:
    if version is None:
        return f"Loading latest version of {model_name}"
    return f"Loading {model_name} v{version}"

print(f"\n{find_model('claude')}")
print(f"{find_model('claude', 3)}")


# --- Functions returning functions (closures) ---
# A closure 'remembers' the variables from its enclosing scope.
# This is the foundation of how decorators work.
def make_multiplier(factor: int) -> Callable:
    """Returns a new function that multiplies by 'factor'."""
    def multiplier(x: int) -> int:
        return x * factor    # 'factor' is remembered from outer scope
    return multiplier

triple = make_multiplier(3)
times_ten = make_multiplier(10)

print(f"\nTriple 5: {triple(5)}")       # 15
print(f"Times 10, 7: {times_ten(7)}")  # 70
