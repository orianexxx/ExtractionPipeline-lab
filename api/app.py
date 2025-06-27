from fastapi import FastAPI, Depends
from fastapi.responses import JSONResponse
from fastapi.openapi.docs import get_swagger_ui_html
from dotenv import load_dotenv

# Load environment variables before importing settings
load_dotenv(".env", override=True)

from auth.basic import verify_credentials
from auth.apikey import verify_api_key
from config.env_config import settings
from config.logging_config import configure_logging

from controllers.add_content import image as add_image_controller
from controllers.add_content import video as add_video_controller
from controllers.search_by import text as search_text_controller
from controllers.search_by import image as search_image_controller
log = configure_logging()

app = FastAPI(
    title=settings.api_name,
    description="A modular API for adding and searching visual content.",
    version="1.0.0",
    docs_url=None,
    openapi_url=None
)

# --- Include Routers from Controllers ---

app.include_router(
    add_image_controller.router,
    prefix="/add-content/image",
    tags=["Add Content"],
    dependencies=[Depends(verify_api_key)]
)
app.include_router(
    add_video_controller.router,
    prefix="/add-content/video",
    tags=["Add Content"],
    dependencies=[Depends(verify_api_key)]
)

# Search By Routes
app.include_router(
    search_text_controller.router,
    prefix="/search-by/text",
    tags=["Search"],
    dependencies=[Depends(verify_api_key)]
)
app.include_router(
    search_image_controller.router,
    prefix="/search-by/image",
    tags=["Search"],
    dependencies=[Depends(verify_api_key)]
)


# --- Root Endpoint ---
@app.get("/", tags=["Root"])
def read_root():
    return {"status": "ok", "message": "Welcome to the Visual Search API"}

# Debug endpoint for testing
@app.get("/debug/settings", tags=["Debug"])
def debug_settings():
    return {
        "api_username": settings.api_username,
        "api_password": "***" if settings.api_password else None,
        "api_key": "***" if settings.api_key else None,
        "api_name": settings.api_name
    }

# Custom Swagger UI Route
@app.get("/api/docs", dependencies=[Depends(verify_credentials)])
def custom_swagger_ui():
    return get_swagger_ui_html(openapi_url="/api/openapi.json", title=settings.api_name + " Docs")

@app.get("/api/openapi.json", dependencies=[Depends(verify_credentials)])
def custom_openapi():
    return JSONResponse(app.openapi())
