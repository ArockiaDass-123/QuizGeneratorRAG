from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import router
from chroma_db import initialize_database

app = FastAPI(title="Sports Quiz Agent API")

# Setup CORS to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Vector DB on startup
@app.on_event("startup")
async def startup_event():
    print("Starting up API and initializing database...")
    initialize_database()

# Include Routes
app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
