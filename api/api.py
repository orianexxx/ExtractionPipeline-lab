# app/main.py
from fastapi import FastAPI
from app.features.add_content import endpoints as add_content_endpoints
from app.features.search_by import endpoints as search_by_endpoints
from app.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    # ... other metadata
)

app.include_router(add_content_endpoints.router, prefix="/add-content", tags=["Content Addition"])
app.include_router(search_by_endpoints.router, prefix="/search-by", tags=["Content Search"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Search API"}
    