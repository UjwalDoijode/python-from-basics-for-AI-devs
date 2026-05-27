# ============================================================
# classes_oop.py
# ------------------------------------------------------------
# Python classes follow standard OOP principles (encapsulation,
# inheritance, polymorphism). The key difference: Python uses
# 'self' explicitly — unlike Java/C#'s implicit 'this'.
# Understanding classes is essential for reading PyTorch models,
# FastAPI apps, and building structured AI pipelines.
# ============================================================

from typing import Optional


# ============================================================
# BASIC CLASS
# ============================================================

class AIModel:
    """
    Represents a basic AI language model.
    __init__ is the constructor — called when you create an instance.
    'self' is equivalent to 'this' in Java/JS/C# but is EXPLICIT in Python.
    """

    # Class variable — shared across ALL instances of the class
    # (like a static field in Java)
    model_count: int = 0

    def __init__(self, name: str, version: float, max_tokens: int = 4096):
        # Instance variables — unique to each object
        # Always set them in __init__ with self.variable_name
        self.name = name
        self.version = version
        self.max_tokens = max_tokens
        self.is_loaded = False

        # Increment the class-level counter whenever a new model is created
        AIModel.model_count += 1

    def load(self) -> None:
        """Simulate loading the model into memory."""
        print(f"Loading {self.name} v{self.version}...")
        self.is_loaded = True

    def generate(self, prompt: str, temperature: float = 0.7) -> str:
        """Generate a response (simulated)."""
        if not self.is_loaded:
            raise RuntimeError(f"Model {self.name} is not loaded. Call .load() first.")
        return f"[{self.name}] Response to: '{prompt}' (temp={temperature})"

    # __str__ defines how the object looks when printed (like toString() in Java)
    def __str__(self) -> str:
        status = "loaded" if self.is_loaded else "not loaded"
        return f"AIModel(name={self.name}, version={self.version}, status={status})"

    # __repr__ is for developers — used in the Python REPL and debugging
    def __repr__(self) -> str:
        return f"AIModel(name='{self.name}', version={self.version})"


# Creating instances
model_a = AIModel("claude", 3.5)
model_b = AIModel("gpt", 4.0, max_tokens=8192)

model_a.load()
print(model_a)
print(model_a.generate("What is Python?"))
print(f"\nTotal models created: {AIModel.model_count}")


# ============================================================
# INHERITANCE
# ============================================================

class ChatModel(AIModel):
    """
    A specialized AI model with multi-turn conversation support.
    Inherits from AIModel (the parent/base class).
    """

    def __init__(self, name: str, version: float, system_prompt: str = ""):
        # Call the parent class __init__ using super()
        # This is like calling super() in Java or base() in C#
        super().__init__(name, version)
        self.system_prompt = system_prompt
        self.conversation_history: list[dict] = []

    def add_message(self, role: str, content: str) -> None:
        """Add a message to the conversation history."""
        self.conversation_history.append({"role": role, "content": content})

    def chat(self, user_message: str) -> str:
        """Simulate a chat interaction."""
        if not self.is_loaded:
            self.load()

        self.add_message("user", user_message)

        # Simulate response
        response = f"[Chat] Response to '{user_message}' with {len(self.conversation_history)} turns"
        self.add_message("assistant", response)
        return response

    def clear_history(self) -> None:
        """Clear the conversation history."""
        self.conversation_history = []
        print("Conversation history cleared.")

    # Override the parent's __str__ method (polymorphism)
    def __str__(self) -> str:
        turns = len(self.conversation_history) // 2
        return f"ChatModel(name={self.name}, turns={turns})"


chat = ChatModel("claude", 3.5, system_prompt="You are a Python tutor.")
print(f"\n{chat}")
print(chat.chat("What is a list comprehension?"))
print(chat.chat("Can you give me an example?"))
print(f"History length: {len(chat.conversation_history)}")

# isinstance() checks work with inheritance
print(f"\nchat is AIModel: {isinstance(chat, AIModel)}")       # True
print(f"chat is ChatModel: {isinstance(chat, ChatModel)}")     # True


# ============================================================
# PROPERTIES AND STATIC METHODS
# ============================================================

class ModelConfig:
    """
    Demonstrates @property (computed attributes) and
    @staticmethod (utility methods that don't need self).
    """

    def __init__(self, temperature: float, max_tokens: int):
        # Convention: _variable (single underscore) = "private" (not enforced)
        self._temperature = temperature
        self.max_tokens = max_tokens

    # @property turns a method into an attribute — no () needed to call it
    # Like a getter in Java, but cleaner to use
    @property
    def temperature(self) -> float:
        return self._temperature

    # @property.setter allows setting the value with validation
    @temperature.setter
    def temperature(self, value: float) -> None:
        if not 0.0 <= value <= 2.0:
            raise ValueError(f"Temperature must be between 0 and 2, got {value}")
        self._temperature = value

    @property
    def is_creative(self) -> bool:
        """Computed property — no stored value, calculated on access."""
        return self._temperature > 1.0

    # @staticmethod — doesn't need self, belongs to the class for organization
    # Like a static method in Java
    @staticmethod
    def from_preset(preset: str) -> "ModelConfig":
        """Factory method — create a config from a named preset."""
        presets = {
            "precise":  ModelConfig(temperature=0.1, max_tokens=500),
            "balanced": ModelConfig(temperature=0.7, max_tokens=1000),
            "creative": ModelConfig(temperature=1.5, max_tokens=2000),
        }
        if preset not in presets:
            raise ValueError(f"Unknown preset: {preset}. Choose from {list(presets.keys())}")
        return presets[preset]


config = ModelConfig(0.7, 1000)
print(f"\nTemperature: {config.temperature}")    # No () — it's a property
print(f"Is creative: {config.is_creative}")

config.temperature = 1.8   # Calls the setter, validates the value
print(f"New temperature: {config.temperature}")
print(f"Now creative: {config.is_creative}")

# Using the factory method (static method)
precise_config = ModelConfig.from_preset("precise")
print(f"\nPrecise config temp: {precise_config.temperature}")
