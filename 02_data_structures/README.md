# 02 — Data Structures

Python's built-in data structures are far more powerful and ergonomic than in most languages.
Understanding these deeply is critical for AI/ML work where you're constantly transforming data.

## Files

| File | What It Covers |
|---|---|
| `lists_and_tuples.py` | Lists (mutable arrays), tuples (immutable), slicing |
| `dicts_and_sets.py` | Dictionaries, sets, defaultdict, Counter |
| `strings_advanced.py` | String methods, slicing, regex basics |

## Key Mental Model

| Python | JavaScript | Java | Go |
|---|---|---|---|
| `list` | `Array` | `ArrayList` | `slice` |
| `tuple` | (frozen array) | (no direct equiv) | (no direct equiv) |
| `dict` | `Object` / `Map` | `HashMap` | `map` |
| `set` | `Set` | `HashSet` | `map[T]struct{}` |

## Why This Matters for AI
- **Lists** store datasets, batches of training examples, model outputs
- **Dicts** store model config, hyperparameters, API responses (JSON)
- **Sets** handle vocabulary uniqueness in NLP
- **Tuples** are used for fixed-size things like matrix shapes: `(batch_size, seq_len, embed_dim)`
