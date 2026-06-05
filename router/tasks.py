from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from open_router import chat, DEFAULT_MODEL, get_reply, MODELS

router = APIRouter(prefix="/tasks", tags=["Tasks"])

class TaskRequest(BaseModel):
    title: str
    model: str = DEFAULT_MODEL

class TaskResponse(BaseModel):
    title: str
    description: str
    model_used: str


@router.post("/generate", response_model=TaskResponse)
async def generate_description(request: TaskRequest):
    if not request.title.strip():
        raise HTTPException(status_code=400, detail="Title cannot be empty")

    messages = [
        {
            "role": "system",
            "content": (
                "You are a professional project manager. "
                "Generate a clear, concise and professional task description "
                "based on the task title provided. "
                "Description should be 3-5 sentences max."
            )
        },
        {
            "role": "user",
            "content": f"Generate a task description for {request.title}."
        }
    ]

    # Fallback logic — pehle requested model try karo, phir baaki sab
    models_to_try = [request.model] + [m for m in MODELS if m != request.model]
    last_error = None

    for model in models_to_try:
        try:
            response = await chat(messages=messages, model=model)
            description = get_reply(response)

            if not description or "Error" in description:
                continue  # agli model try karo

            return TaskResponse(
                title=request.title,
                description=description,
                model_used=model  # jo model kaam aaya woh return karo
            )
        except Exception as e:
            last_error = str(e)
            print(f"Model {model} failed: {last_error}, trying next...")
            continue  # loop jari rakho

    # Saare models fail ho gaye
    raise HTTPException(
        status_code=500,
        detail=f"All models failed. Last error: {last_error}"
    )


@router.get("/models")
async def get_models():
    return {"available_models": MODELS}