from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Business MMO Agent System",
    description="The Command Center API for your AI Workforce",
    version="0.1.0"
)

# Allow the CEO's Dashboard to talk to us
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {
        "system_status": "ONLINE",
        "message": "Welcome back, CEO. The workforce is ready."
    }

@app.get("/health")
async def health_check():
    # TODO: Check Qdrant and Postgres connection
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
