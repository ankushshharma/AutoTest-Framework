from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import auth_router

app = FastAPI(title="Keyword Driven Automation Framework")

# Configure CORS
origins = [
    "http://localhost:3000",  # React default port
    "http://localhost:5173",  # Vite default port
    "http://127.0.0.1:5173",  # Alternative localhost
    "http://localhost:3001",  # Alternative React port
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],  # Allows all HTTP methods (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Allows all headers (Authorization, Content-Type, etc.)
)

app.include_router(auth_router.router, prefix="/auth", tags=["Auth"])



@app.get("/")
async def root():
    return {"message": "Backend is up and running"}
