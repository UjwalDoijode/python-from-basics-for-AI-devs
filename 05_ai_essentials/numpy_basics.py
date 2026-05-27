# ============================================================
# numpy_basics.py
# ------------------------------------------------------------
# NumPy (Numerical Python) is the backbone of ALL AI/ML in Python.
# It provides fast multi-dimensional arrays (ndarray) and math operations.
# PyTorch tensors, TensorFlow tensors, and Pandas DataFrames are all
# built on top of NumPy concepts. Learning NumPy = learning ML math.
# ============================================================

import numpy as np   # 'np' is the universal alias — everyone uses this

print("NumPy version:", np.__version__)


# ============================================================
# CREATING ARRAYS
# ============================================================

# --- From Python lists ---
# A NumPy array is like a Python list BUT: fixed type, fixed size, MUCH faster.
# The reason: NumPy arrays are stored in contiguous memory like C arrays.
vector = np.array([1, 2, 3, 4, 5])           # 1D array (vector)
matrix = np.array([[1, 2, 3], [4, 5, 6]])     # 2D array (matrix)

print(f"\nvector: {vector}")
print(f"matrix:\n{matrix}")
print(f"vector.shape: {vector.shape}")   # (5,) — tuple with one element
print(f"matrix.shape: {matrix.shape}")   # (2, 3) — 2 rows, 3 columns
print(f"matrix.dtype: {matrix.dtype}")   # int64 — all elements are the same type!


# --- Useful array creation functions ---
# These are how you initialize weight matrices, bias vectors, etc. in ML

# zeros and ones — common for initializing tensors
zeros = np.zeros((3, 4))           # 3x4 matrix of 0.0s
ones = np.ones((2, 5))             # 2x5 matrix of 1.0s
identity = np.eye(3)               # 3x3 identity matrix (1s on diagonal)

print(f"\nzeros (3x4):\n{zeros}")
print(f"\nidentity (3x3):\n{identity}")

# arange is like Python's range() but returns a NumPy array
arr = np.arange(0, 10, 2)         # [0, 2, 4, 6, 8]
print(f"\narange: {arr}")

# linspace gives N evenly spaced values between start and end
# Used for creating activation function plots, learning rate schedules, etc.
linear = np.linspace(0, 1, 5)     # [0.0, 0.25, 0.5, 0.75, 1.0]
print(f"linspace: {linear}")

# Random arrays — essential for initializing neural network weights
np.random.seed(42)                 # Set seed for reproducibility
rand_matrix = np.random.randn(3, 4)   # Normal distribution (mean=0, std=1)
rand_uniform = np.random.rand(3, 4)   # Uniform distribution [0, 1)
print(f"\nrandom normal:\n{rand_matrix}")


# ============================================================
# ARRAY OPERATIONS — VECTORIZED (NO LOOPS NEEDED)
# ============================================================

# --- Element-wise operations ---
# In NumPy, operations apply to the ENTIRE array at once.
# This is called "vectorization" and is much faster than looping.
a = np.array([1, 2, 3, 4])
b = np.array([10, 20, 30, 40])

print(f"\na + b = {a + b}")       # [11, 22, 33, 44]
print(f"a * b = {a * b}")         # [10, 40, 90, 160] — element-wise
print(f"a ** 2 = {a ** 2}")       # [1, 4, 9, 16]
print(f"a * 2 = {a * 2}")         # [2, 4, 6, 8] — broadcasting scalar


# --- Statistical operations ---
data = np.array([2, 4, 4, 4, 5, 5, 7, 9])

print(f"\nData: {data}")
print(f"Mean:    {np.mean(data):.2f}")
print(f"Std dev: {np.std(data):.2f}")
print(f"Min:     {np.min(data)}, Max: {np.max(data)}")
print(f"Sum:     {np.sum(data)}")


# --- Reshaping arrays ---
# Reshaping is extremely common in ML when you need to change tensor dimensions.
flat = np.arange(12)               # [0, 1, 2, ..., 11]
matrix = flat.reshape(3, 4)        # Reshape to 3 rows, 4 cols
print(f"\nFlat: {flat}")
print(f"Reshaped to (3,4):\n{matrix}")

# -1 means "figure out this dimension automatically"
reshaped = flat.reshape(2, -1)     # 2 rows, NumPy calculates columns = 6
print(f"Reshaped (2, -1):\n{reshaped}")

# Flatten — collapse any shape to 1D
back_to_flat = matrix.flatten()
print(f"Flattened: {back_to_flat}")


# --- Matrix multiplication (@) ---
# NOT the same as * (element-wise). @ is true matrix multiplication.
# This is the core operation in neural networks (weights × inputs).
W = np.array([[1, 2], [3, 4], [5, 6]])   # 3x2 weight matrix
x = np.array([[1], [2]])                  # 2x1 input vector

output = W @ x    # (3x2) @ (2x1) = (3x1)
print(f"\nW @ x =\n{output}")


# ============================================================
# INDEXING AND SLICING
# ============================================================

# NumPy indexing is like Python list slicing but for N dimensions.
data = np.array([[1, 2, 3, 4],
                 [5, 6, 7, 8],
                 [9, 10, 11, 12]])

print(f"\nFull matrix:\n{data}")
print(f"Element [1][2]: {data[1, 2]}")           # 7
print(f"Row 0: {data[0, :]}")                     # [1, 2, 3, 4]
print(f"Column 2: {data[:, 2]}")                  # [3, 7, 11]
print(f"Sub-matrix [0:2, 1:3]:\n{data[0:2, 1:3]}")  # 2x2 block


# --- Boolean masking — filter by condition ---
# This is how you filter datasets in ML (e.g., remove outliers).
values = np.array([0.1, 0.8, 0.3, 0.9, 0.05, 0.7])
high_confidence = values[values > 0.5]   # Select where condition is True
print(f"\nAll values: {values}")
print(f"High confidence (>0.5): {high_confidence}")


# ============================================================
# REAL AI USE CASE: Softmax function
# ============================================================

# Softmax converts raw model scores (logits) to probabilities.
# It's the last layer of most classification neural networks.
# Here we implement it with NumPy to show how math maps to code.

def softmax(logits: np.ndarray) -> np.ndarray:
    """
    Convert raw logits to probabilities using the softmax function.
    exp(x_i) / sum(exp(x_j) for all j)
    We subtract max for numerical stability — a standard trick.
    """
    # Subtract max to prevent overflow (e^1000 = infinity)
    shifted = logits - np.max(logits)
    exps = np.exp(shifted)
    return exps / np.sum(exps)

# Simulate a model's raw output for 3 classes (dog, cat, bird)
logits = np.array([2.5, 1.0, 0.1])
probs = softmax(logits)

classes = ["dog", "cat", "bird"]
print(f"\nLogits: {logits}")
print(f"Probabilities: {probs}")
print(f"Sum: {probs.sum():.6f}")   # Should be exactly 1.0
print(f"Prediction: {classes[np.argmax(probs)]}")
