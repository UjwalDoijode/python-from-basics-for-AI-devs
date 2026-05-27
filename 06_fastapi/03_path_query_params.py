# ============================================================
# 03_path_query_params.py
# ------------------------------------------------------------
# FastAPI handles three types of input parameters:
#   1. Path parameters  — /users/{user_id}
#   2. Query parameters — /search?q=python&limit=10
#   3. Headers          — Authorization: Bearer token123
#
# FastAPI determines which is which based on where you declare them.
#
# Run: uvicorn 06_fastapi.03_path_query_params:app --reload --port 8002
# ============================================================

from fastapi import FastAPI, Query, Path, Header, Depends, HTTPException
from typing import Optional
from enum import Enum


app = FastAPI(title="Parameters Demo")


# ============================================================
# PATH PARAMETERS
# ============================================================

# --- Basic path parameter ---
# Variables in the path {var} become required function parameters.
# FastAPI automatically validates the type — if you say int, it must be int.
@app.get("/users/{user_id}")
def get_user(user_id: int):
    """
    Path parameter: user_id must be an integer.
    If you pass /users/abc, FastAPI returns 422 automatically.
    """
    return {"user_id": user_id, "name": f"User #{user_id}"}


# --- Path parameter with validation ---
# Use Path() to add constraints (like Field() for request bodies)
@app.get("/models/{model_name}/versions/{version}")
def get_model_version(
    model_name: str = Path(..., min_length=3, max_length=50, description="The model name"),
    version: int = Path(..., ge=1, le=100, description="Version number (1-100)")
):
    """
    Multiple path parameters in one route.
    Both are validated automatically.
    """
    return {
        "model": model_name,
        "version": version,
        "endpoint": f"/models/{model_name}/v{version}"
    }


# --- Enum path parameter ---
# FastAPI automatically validates that the value is a valid enum member.
class ModelSize(str, Enum):
    small = "small"
    medium = "medium"
    large = "large"

@app.get("/models/size/{size}")
def get_models_by_size(size: ModelSize):
    """
    Enum path param — only 'small', 'medium', 'large' are valid.
    """
    token_limits = {"small": 4096, "medium": 8192, "large": 32768}
    return {
        "size": size.value,
        "max_tokens": token_limits[size.value]
    }


# ============================================================
# QUERY PARAMETERS
# ============================================================

# --- Basic query parameters ---
# Any parameter NOT in the path is a query parameter by default.
# They come after ? in the URL: /search?query=python&limit=10&page=1
@app.get("/search")
def search(
    query: str,                  # Required: must be in URL as ?query=...
    limit: int = 10,             # Optional with default: ?limit=5
    page: int = 1,               # Optional with default: ?page=2
    case_sensitive: bool = False # Optional bool: ?case_sensitive=true
):
    """
    Search endpoint with query parameters.
    URL example: /search?query=python&limit=5&page=2
    """
    return {
        "query": query,
        "limit": limit,
        "page": page,
        "case_sensitive": case_sensitive,
        "offset": (page - 1) * limit,
        "results": [f"Result {i+1} for '{query}'" for i in range(limit)]
    }


# --- Query parameters with validation ---
# Use Query() to add constraints and documentation
@app.get("/datasets")
def list_datasets(
    name: Optional[str] = Query(default=None, description="Filter by name"),
    min_size: int = Query(default=0, ge=0, description="Minimum dataset size"),
    max_size: Optional[int] = Query(default=None, gt=0, description="Maximum dataset size"),
    tags: list[str] = Query(default=[], description="Filter by tags (can repeat: ?tags=a&tags=b)")
):
    """
    List datasets with multiple optional filters.
    Note: list query params use: ?tags=nlp&tags=classification
    """
    return {
        "filters": {
            "name": name,
            "min_size": min_size,
            "max_size": max_size,
            "tags": tags
        },
        "message": "In a real app, this would query a database"
    }


# ============================================================
# HEADERS
# ============================================================

# --- Reading request headers ---
# Use Header() to declare header parameters.
# FastAPI auto-converts hyphens to underscores: X-Api-Version → x_api_version
@app.get("/info")
def get_info(
    user_agent: Optional[str] = Header(default=None),
    accept_language: Optional[str] = Header(default=None)
):
    """
    Reads standard HTTP headers from the request.
    """
    return {
        "user_agent": user_agent,
        "accept_language": accept_language,
        "message": "Headers read successfully"
    }


# ============================================================
# DEPENDENCY INJECTION — FASTAPI'S SUPERPOWER
# ============================================================

# Dependency injection lets you reuse logic across multiple endpoints.
# Common uses: auth validation, database connections, rate limiting.

# --- Simple auth dependency ---
# This function will run BEFORE the endpoint handler.
# If it raises HTTPException, the endpoint never runs.
def verify_api_key(x_api_key: str = Header(..., description="Your API key")):
    """
    Dependency: validates the X-Api-Key header.
    Used by protected endpoints via Depends(verify_api_key).
    """
    valid_keys = {"test-key-123", "prod-key-abc"}
    if x_api_key not in valid_keys:
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing API key"
        )
    return x_api_key   # Returned value is passed to the endpoint


# --- Using the dependency ---
@app.get("/protected")
def protected_endpoint(api_key: str = Depends(verify_api_key)):
    """
    Protected endpoint — requires a valid X-Api-Key header.
    Depends(verify_api_key) runs verify_api_key first.
    Try it: curl -H "X-Api-Key: test-key-123" http://localhost:8002/protected
    """
    return {
        "message": "You have access!",
        "api_key_used": api_key[:8] + "..."   # Mask the key in the response
    }


# --- Pagination dependency (reusable across endpoints) ---
# Instead of adding limit/page to every endpoint, define once and reuse.
class PaginationParams:
    def __init__(
        self,
        page: int = Query(default=1, ge=1),
        limit: int = Query(default=10, ge=1, le=100)
    ):
        self.page = page
        self.limit = limit
        self.offset = (page - 1) * limit

@app.get("/articles")
def list_articles(pagination: PaginationParams = Depends(PaginationParams)):
    """Uses the PaginationParams dependency — clean and reusable."""
    return {
        "page": pagination.page,
        "limit": pagination.limit,
        "offset": pagination.offset,
        "articles": [f"Article {i + pagination.offset}" for i in range(pagination.limit)]
    }

@app.get("/comments")
def list_comments(pagination: PaginationParams = Depends(PaginationParams)):
    """Also uses PaginationParams — same logic, zero duplication."""
    return {
        "page": pagination.page,
        "limit": pagination.limit,
        "comments": [f"Comment {i + pagination.offset}" for i in range(pagination.limit)]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("03_path_query_params:app", host="0.0.0.0", port=8002, reload=True)
