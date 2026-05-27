# ============================================================
# 04_ai_endpoint.py
# ------------------------------------------------------------
# A full AI-powered FastAPI app that calls the Anthropic Claude API.
# This is a real-world pattern for building AI chat backends.
#
# SETUP:
#   1. Add ANTHROPIC_API_KEY=sk-ant-... to your .env file
#   2. pip install anthropic python-dotenv
#
# Run: uvicorn 06_fastapi.04_ai_endpoint:app --reload --port 8003
# Test: http://localhost:8003/docs
# ============================================================

import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from dotenv import load_dotenv
import anthropic
from datetime import datetime


# Load .env file
load_dotenv()


app = FastAPI(
    title="AI Chat API",
    description="A FastAPI backend that uses Claude for AI responses.",
    version="1.0.0"
)


# ============================================================
# PYDANTIC MODELS
# ============================================================

class Message(BaseModel):
    """A single message in a conversation."""
    role: str = Field(..., pattern="^(user|assistant)$")
    content: str = Field(..., min_length=1)


class ChatRequest(BaseModel):
    """Request body for the /chat endpoint."""
    message: str = Field(..., min_length=1, max_length=10000, description="User's message")
    system_prompt: Optional[str] = Field(
        default="You are a helpful AI assistant.",
        max_length=2000,
        description="System prompt to customize AI behavior"
    )
    temperature: float = Field(default=0.7, ge=0.0, le=2.0)
    max_tokens: int = Field(default=500, ge=1, le=4096)

    model_config = {
        "json_schema_extra": {
            "examples": [{
                "message": "Explain list comprehensions in Python",
                "system_prompt": "You are a concise Python tutor.",
                "temperature": 0.7,
                "max_tokens": 300
            }]
        }
    }


class ChatResponse(BaseModel):
    """Response from the /chat endpoint."""
    response: str
    input_tokens: int
    output_tokens: int
    model: str
    timestamp: str


class ConversationRequest(BaseModel):
    """Request for multi-turn conversation endpoint."""
    messages: list[Message] = Field(..., min_length=1, description="Full conversation history")
    system_prompt: str = Field(default="You are a helpful AI assistant.")
    temperature: float = Field(default=0.7, ge=0.0, le=2.0)
    max_tokens: int = Field(default=500, ge=1, le=4096)


class SummarizeRequest(BaseModel):
    """Request for the /summarize endpoint."""
    text: str = Field(..., min_length=50, max_length=50000, description="Text to summarize")
    max_sentences: int = Field(default=3, ge=1, le=10)
    style: str = Field(default="concise", pattern="^(concise|detailed|bullet_points)$")


# ============================================================
# HELPER FUNCTION
# ============================================================

def get_claude_client() -> anthropic.Anthropic:
    """
    Returns an Anthropic client.
    Raises HTTPException if the API key is not configured.
    """
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise HTTPException(
            status_code=503,
            detail="ANTHROPIC_API_KEY is not configured. Add it to your .env file."
        )
    return anthropic.Anthropic(api_key=api_key)


# ============================================================
# ENDPOINTS
# ============================================================

@app.get("/")
def root():
    """API information and available endpoints."""
    return {
        "name": "AI Chat API",
        "endpoints": {
            "POST /chat": "Send a single message to Claude",
            "POST /conversation": "Multi-turn conversation with history",
            "POST /summarize": "Summarize long text",
            "GET /models": "List available models",
            "GET /health": "Health check"
        },
        "docs": "/docs"
    }


@app.get("/health")
def health():
    api_key_set = bool(os.getenv("ANTHROPIC_API_KEY"))
    return {
        "status": "healthy",
        "api_key_configured": api_key_set,
        "timestamp": datetime.now().isoformat()
    }


# --- POST /chat — single-turn conversation ---
@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """
    Send a single message to Claude and get a response.
    For multi-turn conversations, use /conversation instead.
    """
    client = get_claude_client()

    try:
        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=request.max_tokens,
            system=request.system_prompt,
            messages=[
                {"role": "user", "content": request.message}
            ]
        )
    except anthropic.AuthenticationError:
        raise HTTPException(status_code=401, detail="Invalid Anthropic API key")
    except anthropic.RateLimitError:
        raise HTTPException(status_code=429, detail="Rate limit exceeded. Try again later.")
    except anthropic.APIError as e:
        raise HTTPException(status_code=502, detail=f"Claude API error: {str(e)}")

    return {
        "response": message.content[0].text,
        "input_tokens": message.usage.input_tokens,
        "output_tokens": message.usage.output_tokens,
        "model": message.model,
        "timestamp": datetime.now().isoformat()
    }


# --- POST /conversation — multi-turn conversation ---
@app.post("/conversation")
def conversation(request: ConversationRequest):
    """
    Send a full conversation history and get Claude's next response.
    The client must track and send the full history each request.
    """
    client = get_claude_client()

    # Convert our Message objects to the dict format Claude expects
    messages = [{"role": m.role, "content": m.content} for m in request.messages]

    try:
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=request.max_tokens,
            system=request.system_prompt,
            messages=messages
        )
    except anthropic.APIError as e:
        raise HTTPException(status_code=502, detail=str(e))

    # Return the updated history with Claude's response added
    updated_history = messages + [
        {"role": "assistant", "content": response.content[0].text}
    ]

    return {
        "response": response.content[0].text,
        "conversation_history": updated_history,
        "turn_count": len(updated_history) // 2,
        "usage": {
            "input_tokens": response.usage.input_tokens,
            "output_tokens": response.usage.output_tokens
        }
    }


# --- POST /summarize — AI-powered summarization ---
@app.post("/summarize")
def summarize(request: SummarizeRequest):
    """
    Summarizes text using Claude. Supports different summary styles.
    """
    client = get_claude_client()

    # Build a specific prompt based on the style
    style_instructions = {
        "concise": f"Summarize in {request.max_sentences} sentences.",
        "detailed": f"Write a detailed summary in {request.max_sentences} paragraphs.",
        "bullet_points": f"Summarize in {request.max_sentences} bullet points."
    }

    prompt = f"""Please summarize the following text.
{style_instructions[request.style]}

Text to summarize:
{request.text}"""

    try:
        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=500,
            system="You are an expert at summarizing text clearly and accurately.",
            messages=[{"role": "user", "content": prompt}]
        )
    except anthropic.APIError as e:
        raise HTTPException(status_code=502, detail=str(e))

    return {
        "summary": message.content[0].text,
        "original_length": len(request.text),
        "summary_length": len(message.content[0].text),
        "compression_ratio": round(len(message.content[0].text) / len(request.text), 3),
        "style": request.style
    }


@app.get("/models")
def list_models():
    """Lists commonly used Claude models and their characteristics."""
    return {
        "models": [
            {
                "id": "claude-3-5-sonnet-20241022",
                "name": "Claude 3.5 Sonnet",
                "context_window": 200000,
                "best_for": "Most tasks — best balance of speed and capability"
            },
            {
                "id": "claude-3-haiku-20240307",
                "name": "Claude 3 Haiku",
                "context_window": 200000,
                "best_for": "Fast, lightweight tasks — cheapest option"
            },
            {
                "id": "claude-3-opus-20240229",
                "name": "Claude 3 Opus",
                "context_window": 200000,
                "best_for": "Complex reasoning and analysis — most capable"
            }
        ]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("04_ai_endpoint:app", host="0.0.0.0", port=8003, reload=True)
