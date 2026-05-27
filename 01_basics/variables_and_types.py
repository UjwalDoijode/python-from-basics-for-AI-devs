# ============================================================
# variables_and_types.py
# ------------------------------------------------------------
# Python is DYNAMICALLY typed — you don't declare types.
# The interpreter figures out the type at runtime.
# You CAN add type hints (after the colon) for clarity,
# but they are NOT enforced at runtime.
# ============================================================


# --- Basic variable assignment ---
# No 'var', 'let', 'const', 'int', or 'String' needed.
# Just assign. Python infers the type.
name = "Alice"
age = 30
height = 5.7
is_developer = True

print(f"Name: {name}, Age: {age}, Height: {height}, Dev: {is_developer}")
print(f"Types: {type(name)}, {type(age)}, {type(height)}, {type(is_developer)}")


# --- Type hints (optional but recommended) ---
# These do NOT enforce types — they're just documentation + IDE support.
# Think of them like TypeScript types but only for humans and linters.
username: str = "bob_coder"
score: int = 42
temperature: float = 98.6
active: bool = False

print(f"\nWith type hints: {username}, {score}, {temperature}, {active}")


# --- f-strings — Python's string interpolation ---
# f-strings (formatted string literals) are the modern way to embed values.
# Much cleaner than Java's String.format() or JS template literals.
language = "Python"
version = 3.11
message = f"I am learning {language} {version}!"
print(f"\nf-string example: {message}")

# You can also run expressions inside f-strings
print(f"2 + 2 = {2 + 2}")
print(f"Uppercase name: {name.upper()}")


# --- None — Python's null ---
# 'None' is the equivalent of null, nil, or undefined in other languages.
# It is its own type: NoneType
result = None
print(f"\nNone example: {result}, type: {type(result)}")

# The correct way to check for None is 'is None', not == None
if result is None:
    print("result has no value yet")


# --- Multiple assignment (Python-specific) ---
# You can assign multiple variables in one line.
# This is called 'tuple unpacking' and is used heavily in Python.
x, y, z = 10, 20, 30
print(f"\nMultiple assignment: x={x}, y={y}, z={z}")

# Swap variables without a temp variable — Python style!
# In Java/C++ you'd need a temp variable. Not in Python.
x, y = y, x
print(f"After swap: x={x}, y={y}")


# --- Type conversion (casting) ---
# Python does NOT auto-convert types (unlike JS).
# You have to be explicit.
num_str = "42"
num_int = int(num_str)      # str → int
num_float = float(num_str)  # str → float
back_to_str = str(num_int)  # int → str

print(f"\nType conversion: '{num_str}' → {num_int} → {num_float} → '{back_to_str}'")


# --- Checking types ---
# Use isinstance() — preferred over type() == for type checking.
# This is like 'instanceof' in Java.
values = [42, "hello", 3.14, True, None]
for val in values:
    if isinstance(val, int) and not isinstance(val, bool):
        print(f"{val} is an integer")
    elif isinstance(val, str):
        print(f"'{val}' is a string")
    elif isinstance(val, float):
        print(f"{val} is a float")
    elif isinstance(val, bool):
        print(f"{val} is a boolean")
    elif val is None:
        print(f"{val} is None")
