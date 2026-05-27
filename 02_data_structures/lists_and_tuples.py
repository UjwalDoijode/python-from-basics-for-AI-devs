# ============================================================
# lists_and_tuples.py
# ------------------------------------------------------------
# Lists are Python's general-purpose arrays — dynamic, ordered,
# and mutable. Tuples are like lists but immutable (frozen).
# Python's SLICING syntax is unique and extremely powerful —
# it's used everywhere in NumPy and ML code for array operations.
# ============================================================


# ============================================================
# LISTS
# ============================================================

# --- Creating lists ---
# Lists can hold mixed types (though in practice you rarely mix types)
numbers = [1, 2, 3, 4, 5]
mixed = [42, "hello", 3.14, True, None]
nested = [[1, 2], [3, 4], [5, 6]]   # 2D list (like a matrix)
empty = []

# --- Common list operations ---
fruits = ["apple", "banana", "cherry"]

# Append adds to the END — O(1) operation, very fast
fruits.append("date")
print(f"After append: {fruits}")

# Insert at a specific index — O(n), slower
fruits.insert(1, "avocado")
print(f"After insert at 1: {fruits}")

# Remove by value (raises ValueError if not found)
fruits.remove("banana")
print(f"After remove: {fruits}")

# Pop removes and RETURNS the last item (or item at index)
last = fruits.pop()
print(f"Popped: {last}, Remaining: {fruits}")

# Check membership with 'in' — reads naturally like English
if "apple" in fruits:
    print("Apple is in the list")

print(f"Length: {len(fruits)}")
print(f"Sorted: {sorted(fruits)}")     # Returns a NEW sorted list
fruits.sort()                           # Sorts IN PLACE (modifies original)


# --- SLICING — Python's superpower ---
# Syntax: list[start:stop:step]
# 'start' is inclusive, 'stop' is exclusive (same convention as range())
# Negative indices count from the END of the list
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(f"\nFull list:           {numbers}")
print(f"First 3:             {numbers[:3]}")      # [0, 1, 2]
print(f"Last 3:              {numbers[-3:]}")     # [7, 8, 9]
print(f"Middle (3 to 7):     {numbers[3:7]}")     # [3, 4, 5, 6]
print(f"Every 2nd element:   {numbers[::2]}")     # [0, 2, 4, 6, 8]
print(f"Reversed:            {numbers[::-1]}")    # [9, 8, 7, ..., 0]
print(f"Last item:           {numbers[-1]}")      # 9

# Slicing is used constantly in ML — e.g. splitting datasets
dataset = list(range(100))
train = dataset[:80]     # First 80% for training
test = dataset[80:]      # Last 20% for testing
print(f"\nTrain size: {len(train)}, Test size: {len(test)}")


# --- Useful list methods ---
items = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]

print(f"\nCount of 5: {items.count(5)}")        # How many times 5 appears
print(f"Index of 9: {items.index(9)}")          # First position of 9
print(f"Min: {min(items)}, Max: {max(items)}, Sum: {sum(items)}")

# Unpacking a list into separate variables (like JavaScript destructuring)
first, second, *rest = [10, 20, 30, 40, 50]
print(f"\nFirst: {first}, Second: {second}, Rest: {rest}")


# ============================================================
# TUPLES
# ============================================================

# --- Tuples are immutable lists ---
# Once created, you cannot add, remove, or change items.
# Use tuples for data that should NOT change — coordinates, RGB colors,
# database records, model hyperparameters.
point = (3, 7)
rgb_color = (255, 128, 0)
model_shape = (32, 512, 768)   # (batch_size, seq_len, embed_dim) — ML convention

print(f"\nPoint: {point}")
print(f"Color: {rgb_color}")
print(f"Model shape: {model_shape}")

# Tuples support the same slicing and indexing as lists
print(f"X coordinate: {point[0]}, Y coordinate: {point[1]}")

# Unpacking tuples — very common in Python
x, y = point
batch, seq, embed = model_shape
print(f"Unpacked: x={x}, y={y}")
print(f"Model: batch={batch}, seq_len={seq}, embed={embed}")

# Functions often return tuples when returning multiple values
def get_stats(numbers: list) -> tuple:
    # Returning multiple values is actually returning a tuple
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

data = [4, 8, 15, 16, 23, 42]
minimum, maximum, mean = get_stats(data)   # Unpack directly
print(f"\nMin: {minimum}, Max: {maximum}, Mean: {mean:.2f}")

# You cannot modify a tuple — this would raise a TypeError:
# point[0] = 10   ← TypeError: 'tuple' object does not support item assignment
