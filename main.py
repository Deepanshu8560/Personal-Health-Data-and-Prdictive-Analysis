from fastapi import FastAPI
from app.core.config import settings
from app.core.database import engine, Base
from app.api.api import api_router
import uvicorn

from fastapi.middleware.wsgi import WSGIMiddleware
from app.dashboard.app import create_dash_app
from app.dashboard.callbacks import register_callbacks

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

dash_app = create_dash_app(requests_pathname_prefix="/dashboard/")
register_callbacks(dash_app)
app.mount("/dashboard", WSGIMiddleware(dash_app.server))

app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/")
def root():
    return {"message": "Welcome to Personal Health Dashboard API"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
