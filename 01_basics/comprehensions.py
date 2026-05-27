# ============================================================
# comprehensions.py
# ------------------------------------------------------------
# List/dict/set comprehensions are Python's most powerful
# syntax feature for working with collections.
# They replace verbose for-loops with a clean one-liner.
# In AI/ML, comprehensions are used constantly for data prep.
# ============================================================


# --- List Comprehension ---
# Syntax: [expression FOR item IN iterable IF condition]
# Think of it as: "give me X for each item in Y where condition"

# Old way (verbose — like Java or C style)
squares_old = []
for n in range(1, 6):
    squares_old.append(n ** 2)

# Python way — cleaner and faster (comprehensions are optimized by the interpreter)
squares = [n ** 2 for n in range(1, 6)]
print(f"Squares: {squares}")           # [1, 4, 9, 16, 25]
print(f"Same? {squares == squares_old}")


# --- List Comprehension with a filter (IF condition) ---
# Keep only the even squares
even_squares = [n ** 2 for n in range(1, 11) if n % 2 == 0]
print(f"Even squares: {even_squares}")  # [4, 16, 36, 64, 100]


# --- Real AI use case: normalize a list of values to 0–1 range ---
# Normalizing data is one of the first steps in every ML pipeline.
raw_values = [10, 20, 30, 40, 50]
min_val = min(raw_values)
max_val = max(raw_values)

normalized = [(v - min_val) / (max_val - min_val) for v in raw_values]
print(f"\nNormalized values: {normalized}")  # [0.0, 0.25, 0.5, 0.75, 1.0]


# --- String processing with comprehensions ---
# Very common for preprocessing text data in NLP tasks.
sentences = ["  Hello World  ", "  Python is great  ", "  AI is fun  "]

# Strip whitespace and lowercase all in one line
cleaned = [s.strip().lower() for s in sentences]
print(f"\nCleaned sentences: {cleaned}")

# Extract only words that are longer than 3 characters
words = ["I", "love", "programming", "in", "Python", "a", "lot"]
long_words = [w for w in words if len(w) > 3]
print(f"Long words: {long_words}")


# --- Dictionary Comprehension ---
# Syntax: {key_expr: value_expr FOR item IN iterable}
# Creates a dictionary from a sequence.

# Create a word → length mapping (used in NLP)
word_lengths = {word: len(word) for word in ["apple", "banana", "cherry"]}
print(f"\nWord lengths: {word_lengths}")

# Invert a dictionary (swap keys and values)
original = {"a": 1, "b": 2, "c": 3}
inverted = {value: key for key, value in original.items()}
print(f"Inverted dict: {inverted}")

# AI use case: build a label-to-index map (like tokenizer vocab)
labels = ["cat", "dog", "bird", "fish"]
label_to_idx = {label: idx for idx, label in enumerate(labels)}
print(f"Label to index: {label_to_idx}")


# --- Set Comprehension ---
# Same syntax as list but with {} — creates a set (no duplicates).
# Useful when you need unique values.

# Find all unique characters in a word
word = "programming"
unique_chars = {char for char in word}
print(f"\nUnique chars in '{word}': {sorted(unique_chars)}")

# Get unique token lengths in a sentence (NLP preprocessing)
tokens = ["the", "cat", "sat", "on", "the", "mat", "a", "cat"]
unique_lengths = {len(t) for t in tokens}
print(f"Unique token lengths: {unique_lengths}")


# --- Nested Comprehension ---
# Use carefully — can hurt readability if too complex.
# This flattens a 2D list (matrix) into 1D — common in ML.
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

flat = [item for row in matrix for item in row]
print(f"\nFlattened matrix: {flat}")

# Transpose a matrix (rows become columns)
transposed = [[row[i] for row in matrix] for i in range(3)]
print(f"Transposed: {transposed}")
