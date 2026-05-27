# ============================================================
# strings_advanced.py
# ------------------------------------------------------------
# Strings in Python are immutable sequences of characters.
# Python has excellent built-in string methods that make
# text processing (critical for NLP/AI) very clean.
# ============================================================

import re  # Built-in regex module


# ============================================================
# STRING BASICS AND METHODS
# ============================================================

# --- Python strings are objects with many methods ---
text = "  Hello, World! This is Python.  "

# Cleaning text (very common first step in NLP)
print(text.strip())           # Remove leading/trailing whitespace
print(text.strip().lower())   # Lowercase
print(text.strip().upper())   # Uppercase

# Splitting and joining
sentence = "the quick brown fox"
words = sentence.split()           # Splits on whitespace by default
print(f"\nWords: {words}")

csv_row = "Alice,30,Engineer,New York"
fields = csv_row.split(",")        # Split on a specific character
print(f"CSV fields: {fields}")

# join() is the reverse of split() — combine list into a string
rejoined = " ".join(words)
print(f"Rejoined: {rejoined}")

# Common pattern: clean and split text for NLP
raw = "  Python, is GREAT for AI!  "
cleaned_tokens = raw.strip().lower().replace(",", "").replace("!", "").split()
print(f"\nCleaned tokens: {cleaned_tokens}")


# --- Checking string content ---
print(f"\n'hello'.startswith('he'): {'hello'.startswith('he')}")
print(f"'hello'.endswith('lo'):   {'hello'.endswith('lo')}")
print(f"'hello'.isalpha():        {'hello'.isalpha()}")
print(f"'123'.isnumeric():        {'123'.isnumeric()}")
print(f"'hello world' has 'world': {'world' in 'hello world'}")


# --- Replace and count ---
template = "Hello {name}, your score is {score}."
filled = template.replace("{name}", "Alice").replace("{score}", "95")
print(f"\nFilled template: {filled}")

repetitive = "the cat sat on the mat near the cat"
print(f"Count of 'the': {repetitive.count('the')}")


# --- String formatting approaches ---
name = "Bob"
score = 42
pi = 3.14159265

# f-strings (Python 3.6+) — recommended, most readable
print(f"\nf-string: Hello {name}, score={score}")

# Format specifiers inside f-strings
print(f"Pi to 2 decimals: {pi:.2f}")
print(f"Padded number: {score:05d}")     # 00042 — zero-padded to width 5
print(f"Percentage: {0.857:.1%}")        # 85.7%

# Scientific notation (useful for showing ML loss values)
loss = 0.000234567
print(f"Loss: {loss:.4f}")       # Fixed: 0.0002
print(f"Loss: {loss:.4e}")       # Scientific: 2.3457e-04


# --- Multi-line strings ---
# Triple quotes allow strings across multiple lines.
# Used for docstrings, prompts to AI models, SQL queries, etc.
prompt = """
You are a helpful AI assistant.
Your task is to answer questions clearly and concisely.
Always be polite and accurate.
"""
print(f"\nPrompt length: {len(prompt)} characters")


# ============================================================
# REGULAR EXPRESSIONS (regex)
# ============================================================

# --- regex is used for pattern matching in text ---
# Common in NLP preprocessing, data cleaning, and log parsing.
# Python's built-in 're' module provides full regex support.

sample_text = "Contact us at support@example.com or sales@company.org for help."

# re.findall — find all matches of a pattern
# This pattern matches email addresses (simplified)
email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
emails = re.findall(email_pattern, sample_text)
print(f"\nEmails found: {emails}")

# re.sub — replace matches with something else
# Useful for text sanitization (removing PII before sending to AI)
anonymized = re.sub(email_pattern, "[EMAIL]", sample_text)
print(f"Anonymized: {anonymized}")

# re.search — find the FIRST match (returns a match object or None)
phone_text = "Call me at 555-123-4567 anytime"
phone_match = re.search(r'\d{3}-\d{3}-\d{4}', phone_text)
if phone_match:
    print(f"\nPhone found: {phone_match.group()}")

# re.split — split on a pattern (more powerful than str.split)
text_with_punctuation = "Hello! How are you? Fine, thanks."
sentences = re.split(r'[!?.]', text_with_punctuation)
sentences = [s.strip() for s in sentences if s.strip()]
print(f"\nSentences: {sentences}")
