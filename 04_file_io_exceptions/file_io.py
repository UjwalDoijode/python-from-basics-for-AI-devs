# ============================================================
# file_io.py
# ------------------------------------------------------------
# File I/O in Python uses a 'with' statement (context manager)
# which automatically closes the file — no need for try/finally.
# JSON and CSV are the most common formats in AI/ML work.
# ============================================================

import json
import csv
import os


# ============================================================
# TEXT FILES
# ============================================================

# --- Writing a text file ---
# 'with open(...)' is the CORRECT way to handle files in Python.
# It automatically closes the file even if an error occurs.
# Modes: 'w' = write (overwrites), 'a' = append, 'r' = read (default)
output_path = "/tmp/sample_output.txt"

with open(output_path, "w", encoding="utf-8") as file:
    # encoding="utf-8" is best practice — always specify it
    file.write("Line 1: Python file I/O\n")
    file.write("Line 2: Used for reading datasets\n")
    file.write("Line 3: And saving model outputs\n")

print(f"Written to: {output_path}")


# --- Reading a text file ---
with open(output_path, "r", encoding="utf-8") as file:
    content = file.read()   # Read entire file as one string
print(f"\nFull content:\n{content}")

# Read line by line (memory efficient for large files)
with open(output_path, "r", encoding="utf-8") as file:
    for line_num, line in enumerate(file, start=1):
        print(f"  Line {line_num}: {line.rstrip()}")  # rstrip removes trailing \n

# Read all lines into a list
with open(output_path, "r", encoding="utf-8") as file:
    lines = file.readlines()   # Returns list of strings including \n
print(f"\nNumber of lines: {len(lines)}")


# ============================================================
# JSON FILES
# ============================================================

# JSON is the primary format for AI API requests/responses.
# Python's built-in 'json' module handles this perfectly.

# --- Writing JSON ---
model_config = {
    "model": "claude-3-sonnet",
    "parameters": {
        "temperature": 0.7,
        "max_tokens": 1000,
        "top_p": 0.9
    },
    "system_prompt": "You are a helpful assistant.",
    "tags": ["production", "v2"],
    "enabled": True,
    "version": 2
}

json_path = "/tmp/config.json"
with open(json_path, "w", encoding="utf-8") as f:
    # indent=2 makes it human-readable (pretty-printed)
    json.dump(model_config, f, indent=2)

print(f"\nJSON saved to: {json_path}")


# --- Reading JSON ---
with open(json_path, "r", encoding="utf-8") as f:
    loaded_config = json.load(f)

print(f"Model: {loaded_config['model']}")
print(f"Temperature: {loaded_config['parameters']['temperature']}")


# --- JSON <-> Python dict conversion (without files) ---
# This is what you do when working with API responses (which are strings)
json_string = '{"role": "user", "content": "Hello, how are you?"}'

# json.loads (note the 's' — for string) parses JSON string to dict
message_dict = json.loads(json_string)
print(f"\nParsed JSON: {message_dict}")
print(f"Content: {message_dict['content']}")

# json.dumps (note the 's') converts dict to JSON string
back_to_string = json.dumps(message_dict, indent=2)
print(f"Back to string:\n{back_to_string}")


# ============================================================
# CSV FILES
# ============================================================

# CSV (Comma-Separated Values) is the most common format for ML datasets.

csv_path = "/tmp/dataset.csv"

# --- Writing CSV ---
# DictWriter writes each row as a dictionary — much easier to maintain
fieldnames = ["id", "text", "label", "confidence"]
rows = [
    {"id": 1, "text": "I love Python",        "label": "positive", "confidence": 0.95},
    {"id": 2, "text": "This is frustrating",  "label": "negative", "confidence": 0.87},
    {"id": 3, "text": "Just another day",     "label": "neutral",  "confidence": 0.72},
]

with open(csv_path, "w", newline="", encoding="utf-8") as f:
    # newline="" is required on Windows to prevent extra blank lines
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()     # Write the header row
    writer.writerows(rows)   # Write all data rows

print(f"\nCSV saved to: {csv_path}")


# --- Reading CSV ---
with open(csv_path, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)   # Each row becomes a dictionary
    for row in reader:
        print(f"  ID={row['id']}, label={row['label']}, text='{row['text']}'")


# ============================================================
# CHECKING IF FILES/FOLDERS EXIST
# ============================================================

# Use os.path for cross-platform file operations
print(f"\nFile exists: {os.path.exists(json_path)}")
print(f"Is file: {os.path.isfile(json_path)}")
print(f"File size: {os.path.getsize(json_path)} bytes")

# Create a directory if it doesn't exist
output_dir = "/tmp/ai_outputs"
os.makedirs(output_dir, exist_ok=True)   # exist_ok=True prevents error if already exists
print(f"Directory created/exists: {output_dir}")

# List files in a directory
files = os.listdir("/tmp")
json_files = [f for f in files if f.endswith(".json")]
print(f"JSON files in /tmp: {json_files}")
