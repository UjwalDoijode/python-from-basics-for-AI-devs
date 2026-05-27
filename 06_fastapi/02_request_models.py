# ============================================================
# 02_request_models.py
# ------------------------------------------------------------
# Pydantic models define the SHAPE of request and response data.
# FastAPI uses them for:
#   - Automatic JSON parsing
#   - Input validation (invalid data → 422 error automatically)
#   - Automatic documentation in /docs
#
# Think of Pydantic models as TypeScript interfaces but with runtime validation.
#
# Run: uvicorn 06_fastapi.02_request_models:app --reload --port 8001
# ============================================================

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime
from enum import Enum


app = FastAPI(title="Request Models Demo", version="1.0.0")


# ============================================================
# PYDANTIC MODELS
# ============================================================

# --- Enum for constrained string values ---
# Use Enum when a field should only accept specific values.
# FastAPI/Pydantic validates this automatically.
class SentimentLabel(str, Enum):
    positive = "positive"
    negative = "negative"
    neutral = "neutral"


# --- Request model (what the client SENDS) ---
# Inherit from BaseModel to create a Pydantic model.
# Fields with no default = REQUIRED. Fields with defaults = OPTIONAL.
class TextAnalysisRequest(BaseModel):
    # Field() adds validation constraints and documentation
    text: str = Field(
        ...,               # ... means required (no default)
        min_length=1,
        max_length=10000,
        description="The text to analyze"
    )
    language: str = Field(
        default="en",
        pattern="^[a-z]{2}$",   # Regex: must be exactly 2 lowercase letters
        description="Language code (e.g., 'en', 'es', 'fr')"
    )
    include_keywords: bool = Field(
        default=False,
        description="Whether to extract keywords"
    )

    # Custom validator — runs after basic type validation
    # Used to enforce business rules that can't be expressed with Field()
    @field_validator("text")
    @classmethod
    def text_must_not_be_empty_whitespace(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("text cannot be only whitespace")
        return v.strip()   # Return the cleaned value


# --- Response model (what the server SENDS BACK) ---
# Defining a response model:
#   1. Documents what the endpoint returns in /docs
#   2. Filters out any extra fields you accidentally include
#   3. Validates that your code returns the right data
class TextAnalysisResponse(BaseModel):
    text: str
    word_count: int
    char_count: int
    language: str
    sentiment: SentimentLabel
    confidence: float = Field(ge=0.0, le=1.0)   # ge=greater-or-equal, le=less-or-equal
    keywords: Optional[list[str]] = None
    analyzed_at: datetime


# --- A model for creating items ---
class CreateItemRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    description: Optional[str] = Field(default=None, max_length=500)
    price: float = Field(..., gt=0)    # gt = greater than 0
    quantity: int = Field(default=1, ge=1, le=1000)
    tags: list[str] = Field(default_factory=list)

    # model_config controls Pydantic model behavior
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Python Book",
                    "description": "A comprehensive Python guide",
                    "price": 29.99,
                    "quantity": 5,
                    "tags": ["programming", "python"]
                }
            ]
        }
    }


class ItemResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    price: float
    quantity: int
    tags: list[str]
    created_at: datetime


# ============================================================
# ENDPOINTS
# ============================================================

# --- POST /analyze ---
# The 'request: TextAnalysisRequest' parameter tells FastAPI:
#   "Parse the request body as TextAnalysisRequest JSON"
# If the body is invalid, FastAPI returns 422 Unprocessable Entity automatically.
# response_model tells FastAPI what the response shape will be.
@app.post("/analyze", response_model=TextAnalysisResponse)
def analyze_text(request: TextAnalysisRequest):
    """
    Analyzes text and returns statistics.
    Demonstrates Pydantic request/response models.
    """
    words = request.text.split()

    # Simulate keyword extraction
    keywords = None
    if request.include_keywords:
        keywords = [w.lower() for w in words if len(w) > 4][:5]

    # Simulate sentiment (in reality, you'd call an ML model here)
    import random
    sentiment = random.choice(list(SentimentLabel))

    # Return a dict — FastAPI will validate it against TextAnalysisResponse
    return {
        "text": request.text[:100] + "..." if len(request.text) > 100 else request.text,
        "word_count": len(words),
        "char_count": len(request.text),
        "language": request.language,
        "sentiment": sentiment,
        "confidence": round(random.uniform(0.6, 0.99), 3),
        "keywords": keywords,
        "analyzed_at": datetime.now()
    }


# In-memory store (for demo — in production use a real database)
items_db: dict[int, dict] = {}
next_id = 1


@app.post("/items", response_model=ItemResponse, status_code=201)
def create_item(item: CreateItemRequest):
    """
    Creates a new item. Returns 201 Created on success.
    status_code=201 overrides the default 200.
    """
    global next_id

    new_item = {
        "id": next_id,
        "name": item.name,
        "description": item.description,
        "price": item.price,
        "quantity": item.quantity,
        "tags": item.tags,
        "created_at": datetime.now()
    }
    items_db[next_id] = new_item
    next_id += 1

    return new_item


@app.get("/items/{item_id}", response_model=ItemResponse)
def get_item(item_id: int):
    """
    Retrieves an item by ID.
    Raises 404 if not found — FastAPI converts this to a proper HTTP error response.
    """
    if item_id not in items_db:
        # HTTPException automatically returns the right HTTP error response
        raise HTTPException(
            status_code=404,
            detail=f"Item with id={item_id} not found"
        )
    return items_db[item_id]


@app.get("/items", response_model=list[ItemResponse])
def list_items():
    """Returns all items."""
    return list(items_db.values())


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("02_request_models:app", host="0.0.0.0", port=8001, reload=True)
