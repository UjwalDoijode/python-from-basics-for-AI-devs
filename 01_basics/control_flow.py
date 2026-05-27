# ============================================================
# control_flow.py
# ------------------------------------------------------------
# Python's control flow is similar to other languages but
# uses INDENTATION instead of curly braces {}.
# There is no 'switch' statement — Python 3.10+ has 'match'.
# The 'for' loop iterates over ANY iterable, not just numbers.
# ============================================================


# --- if / elif / else ---
# Notice: no parentheses required around the condition,
# and no curly braces — indentation defines the block.
score = 85

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")   # This will print
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")


# --- One-liner conditional (ternary) ---
# Python's version of: condition ? true_val : false_val
# Read it as: "value_if_true IF condition ELSE value_if_false"
status = "pass" if score >= 50 else "fail"
print(f"Status: {status}")


# --- for loop — iterates over any iterable ---
# Python's for loop is like Java's for-each or JS's for...of.
# It works on lists, strings, ranges, dicts — anything iterable.
languages = ["Python", "JavaScript", "Go", "Rust"]

for lang in languages:
    print(f"Language: {lang}")

# Using range() when you need indices
# range(5) → 0, 1, 2, 3, 4 (end is exclusive, like most languages)
for i in range(5):
    print(f"  Index {i}")

# range(start, stop, step) — like a C-style for loop
for i in range(0, 10, 2):  # 0, 2, 4, 6, 8
    print(f"  Even: {i}")


# --- enumerate() — when you need both index and value ---
# Much cleaner than: for i in range(len(items)): item = items[i]
# This pattern is used constantly in AI/ML code.
fruits = ["apple", "banana", "cherry"]

for index, fruit in enumerate(fruits):
    print(f"  {index}: {fruit}")


# --- zip() — iterate over two lists in parallel ---
# Like Python's version of JS's Array.zip or Java streams zip.
# Very common when pairing inputs and labels in AI datasets.
names = ["Alice", "Bob", "Charlie"]
scores = [95, 82, 78]

for name, score in zip(names, scores):
    print(f"  {name} scored {score}")


# --- while loop ---
# Same as other languages. Use 'break' to exit, 'continue' to skip.
count = 0
while count < 3:
    print(f"  Count: {count}")
    count += 1   # Python has no ++ operator — use += 1


# --- break and continue ---
for i in range(10):
    if i == 3:
        continue   # Skip 3, continue with next iteration
    if i == 6:
        break      # Exit loop entirely at 6
    print(f"  Loop value: {i}")


# --- match statement (Python 3.10+) — like switch/case ---
# This is Python's structural pattern matching.
# Much more powerful than a simple switch — it can match shapes.
command = "quit"

match command:
    case "start":
        print("Starting the program...")
    case "stop" | "quit":
        # The | operator means OR — matches either value
        print("Stopping the program...")
    case "help":
        print("Showing help...")
    case _:
        # _ is the wildcard (default case), like 'default' in switch
        print(f"Unknown command: {command}")


# --- Iterating over a dictionary ---
# In Python, looping over a dict gives you the KEYS by default.
# Use .items() to get key-value pairs — used everywhere in AI config.
model_params = {
    "learning_rate": 0.001,
    "batch_size": 32,
    "epochs": 10
}

for key, value in model_params.items():
    print(f"  {key} = {value}")
