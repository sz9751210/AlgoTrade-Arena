from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import game
from .database import engine, Base

# Create Tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AlgoTrade Arena API", version="0.1.0")

# CORS Setup
origins = [
    "http://localhost:3000",
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(game.router, prefix="/api", tags=["game"])

@app.get("/")
def read_root():
    return {"message": "Welcome to AlgoTrade Arena API"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
