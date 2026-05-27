# ============================================================
# env_and_config.py
# ------------------------------------------------------------
# API keys and secrets should NEVER be hardcoded in source code.
# The standard approach: store them in a .env file and load them
# at runtime with python-dotenv.
# This file also shows patterns for structuring AI app config.
# ============================================================

import os
from dotenv import load_dotenv   # pip install python-dotenv


# ============================================================
# .ENV FILES
# ============================================================

# --- What is a .env file? ---
# A plain text file that stores environment variables.
# It looks like this:
#
#   ANTHROPIC_API_KEY=sk-ant-your-key-here
#   OPENAI_API_KEY=sk-your-openai-key
#   DEBUG=true
#   MAX_TOKENS=1000
#
# IMPORTANT: Add .env to your .gitignore — never commit it!
# Provide a .env.example file instead with placeholder values.

# --- Loading .env ---
# load_dotenv() reads the .env file and sets environment variables.
# After calling this, use os.getenv() to read any variable.
load_dotenv()   # Looks for .env in the current directory by default

# os.getenv() returns None (or a default) if the variable isn't set.
# This is safer than os.environ["KEY"] which raises KeyError if missing.
api_key = os.getenv("ANTHROPIC_API_KEY", "not-set")
debug_mode = os.getenv("DEBUG", "false").lower() == "true"
max_tokens = int(os.getenv("MAX_TOKENS", "1000"))

print(f"API key loaded: {'yes' if api_key != 'not-set' else 'NO — set it in .env'}")
print(f"Debug mode: {debug_mode}")
print(f"Max tokens: {max_tokens}")


# ============================================================
# CONFIG PATTERN WITH DATACLASS
# ============================================================

# Python's @dataclass decorator auto-generates __init__, __repr__,
# __eq__ and more. Think of it as a lightweight class for holding data.
# FastAPI and Pydantic use a similar pattern.
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class AppConfig:
    """
    Central configuration for an AI application.
    Using a dataclass means you get a typed, inspectable config object
    instead of scattered os.getenv() calls throughout your code.
    """
    # Required fields (no default — must be provided)
    anthropic_api_key: str

    # Optional fields with defaults
    model: str = "claude-3-5-sonnet-20241022"
    max_tokens: int = 1000
    temperature: float = 0.7
    debug: bool = False
    system_prompt: str = "You are a helpful AI assistant."

    # field(default_factory=...) is needed for mutable defaults like lists/dicts
    # NEVER do: allowed_models: list = ["a", "b"] — this shares the list across instances!
    allowed_models: list = field(default_factory=lambda: [
        "claude-3-5-sonnet-20241022",
        "claude-3-haiku-20240307",
    ])

    def validate(self) -> None:
        """Validate config values after initialization."""
        if not self.anthropic_api_key or self.anthropic_api_key == "not-set":
            raise ValueError("ANTHROPIC_API_KEY is not set. Add it to your .env file.")
        if not 0.0 <= self.temperature <= 2.0:
            raise ValueError(f"temperature must be 0-2, got {self.temperature}")
        if self.max_tokens <= 0:
            raise ValueError(f"max_tokens must be positive, got {self.max_tokens}")
        if self.model not in self.allowed_models:
            raise ValueError(f"Unknown model: {self.model}. Allowed: {self.allowed_models}")


def load_config() -> AppConfig:
    """
    Factory function: load all config from environment variables.
    This is the single place where env vars are read — keeps the rest
    of the code clean and testable.
    """
    load_dotenv()

    config = AppConfig(
        anthropic_api_key=os.getenv("ANTHROPIC_API_KEY", "not-set"),
        model=os.getenv("MODEL", "claude-3-5-sonnet-20241022"),
        max_tokens=int(os.getenv("MAX_TOKENS", "1000")),
        temperature=float(os.getenv("TEMPERATURE", "0.7")),
        debug=os.getenv("DEBUG", "false").lower() == "true",
    )

    return config


# Load and display config
config = load_config()
print(f"\nLoaded config:")
print(f"  Model:       {config.model}")
print(f"  Max tokens:  {config.max_tokens}")
print(f"  Temperature: {config.temperature}")
print(f"  Debug:       {config.debug}")


# ============================================================
# CREATING A .env.example FILE
# ============================================================

# You should always include a .env.example in your repo.
# It shows teammates what variables are needed without exposing real values.
env_example = """# Copy this file to .env and fill in your values
# Never commit your actual .env file to git!

# Anthropic Claude API key
# Get yours at: https://console.anthropic.com/
ANTHROPIC_API_KEY=sk-ant-your-key-here

# OpenAI API key (optional)
OPENAI_API_KEY=sk-your-openai-key-here

# App settings
MODEL=claude-3-5-sonnet-20241022
MAX_TOKENS=1000
TEMPERATURE=0.7
DEBUG=false
"""

with open("/tmp/.env.example", "w") as f:
    f.write(env_example)

print(f"\n.env.example created. Check it out!")
print("Remember to add .env to your .gitignore!")
