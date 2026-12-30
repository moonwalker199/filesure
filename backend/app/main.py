from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.search import router as search_router
from app.db.database import DB_PATH, initialize_database


@asynccontextmanager
async def lifespan(app: FastAPI):
    if not DB_PATH.exists():
        initialize_database()

    yield


app = FastAPI(
    title="FileSure Company Search API",
    description="Search companies by current name, old name and company number.",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"]
)

app.include_router(
    search_router,
    prefix="/api"
)


@app.get("/")
def home():
    return {
        "message": "FileSure Company Search API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }