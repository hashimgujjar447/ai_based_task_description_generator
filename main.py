from fastapi import FastAPI
from router import tasks
from fastapi.middleware.cors import CORSMiddleware




app=FastAPI(
    title="Task Description Generator",
    description="AI powered task description generator using OpenRouter LLMs",
    version="1.0.0"
)


app.add_middleware(
       CORSMiddleware,
    allow_origins=["http://localhost:3000","https://www.workflowhub.me/"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tasks.router)

@app.get("/")
async def root():
    return {"message": "Task Description Generator API is running 🚀"}