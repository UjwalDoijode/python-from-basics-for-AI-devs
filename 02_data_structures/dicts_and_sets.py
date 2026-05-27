# ============================================================
# dicts_and_sets.py
# ------------------------------------------------------------
# Dictionaries are Python's most-used data structure in AI work.
# Every API response, model config, and JSON payload is a dict.
# Sets are perfect for deduplication and fast membership checks.
# ============================================================

from collections import defaultdict, Counter


# ============================================================
# DICTIONARIES
# ============================================================

# --- Creating dictionaries ---
# Key-value pairs, like JavaScript objects or Java HashMaps.
# Keys must be immutable (strings, ints, tuples — not lists).
person = {
    "name": "Alice",
    "age": 30,
    "role": "ML Engineer"
}

# Access by key
print(f"Name: {person['name']}")

# Use .get() to safely access — returns None (or default) if key missing
# NEVER use person['missing_key'] if you're unsure — it raises KeyError
print(f"Email: {person.get('email')}")                    # None
print(f"Email: {person.get('email', 'not provided')}")    # 'not provided'


# --- Adding and updating ---
person["email"] = "alice@example.com"   # Add new key
person["age"] = 31                       # Update existing key
print(f"\nUpdated person: {person}")


# --- Removing keys ---
removed = person.pop("role")            # Removes and returns value
print(f"Removed role: {removed}")
# del person["email"]                   # Removes without returning


# --- Iterating over a dict ---
# .keys(), .values(), .items() — .items() is most useful
model_config = {
    "model": "gpt-4",
    "temperature": 0.7,
    "max_tokens": 1000,
    "top_p": 0.9
}

for key, value in model_config.items():
    print(f"  {key}: {value}")


# --- Checking if a key exists ---
if "temperature" in model_config:
    print(f"\nTemperature is set to: {model_config['temperature']}")


# --- Merging dictionaries (Python 3.9+) ---
# The | operator merges two dicts. Right side wins on conflict.
defaults = {"temperature": 1.0, "max_tokens": 500, "stream": False}
overrides = {"temperature": 0.5, "max_tokens": 2000}

final_config = defaults | overrides
print(f"\nMerged config: {final_config}")


# --- Nested dictionaries (very common with AI API responses) ---
# API responses from OpenAI, Anthropic etc. are deeply nested dicts.
api_response = {
    "id": "msg_123",
    "model": "claude-3-sonnet",
    "usage": {
        "input_tokens": 100,
        "output_tokens": 250
    },
    "content": [
        {"type": "text", "text": "Hello! How can I help?"}
    ]
}

# Safely navigate nested dicts
usage = api_response.get("usage", {})
input_tokens = usage.get("input_tokens", 0)
print(f"\nTokens used: {input_tokens} input")

# Get first content block safely
content_blocks = api_response.get("content", [])
if content_blocks:
    first_text = content_blocks[0].get("text", "")
    print(f"Response text: {first_text}")


# ============================================================
# COLLECTIONS — SPECIAL DICT TYPES
# ============================================================

# --- defaultdict — never get KeyError on missing keys ---
# When you access a missing key, it creates a default value automatically.
# Use it when building frequency maps, grouping data, etc.
word_groups = defaultdict(list)   # Default value is an empty list

words = ["apple", "ant", "banana", "bee", "cherry", "cat"]
for word in words:
    first_letter = word[0]
    word_groups[first_letter].append(word)   # No KeyError even on first access!

print(f"\nWord groups: {dict(word_groups)}")


# --- Counter — counts occurrences automatically ---
# Perfect for text frequency analysis (core NLP task).
text = "the quick brown fox jumps over the lazy dog the fox"
tokens = text.split()

counter = Counter(tokens)
print(f"\nWord counts: {dict(counter)}")
print(f"Most common 3: {counter.most_common(3)}")   # Returns list of (word, count) tuples


# ============================================================
# SETS
# ============================================================

# --- Sets store UNIQUE items with no order ---
# Think of them as dict keys without values.
# Extremely fast for membership testing (O(1) vs list's O(n)).

fruits_a = {"apple", "banana", "cherry", "date"}
fruits_b = {"banana", "date", "elderberry", "fig"}

# Union — all unique items from both sets
print(f"\nUnion: {fruits_a | fruits_b}")

# Intersection — items in BOTH sets
print(f"Intersection: {fruits_a & fruits_b}")

# Difference — items in A but NOT in B
print(f"Difference A-B: {fruits_a - fruits_b}")

# Symmetric difference — items in one but not both
print(f"Symmetric diff: {fruits_a ^ fruits_b}")


# --- Common use: remove duplicates from a list ---
# Convert list → set → list to deduplicate
tokens_with_dups = ["the", "cat", "sat", "on", "the", "mat", "the", "cat"]
unique_tokens = list(set(tokens_with_dups))
print(f"\nUnique tokens: {sorted(unique_tokens)}")

# Check vocabulary overlap between two documents (NLP use case)
doc1_words = set("the quick brown fox".split())
doc2_words = set("the lazy brown dog".split())
shared_vocab = doc1_words & doc2_words
print(f"Shared vocabulary: {shared_vocab}")
