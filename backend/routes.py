from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from rag import generate_quiz_chain

router = APIRouter()

class QuizRequest(BaseModel):
    sport: str
    difficulty: str

@router.post("/generate")
async def generate_quiz(request: QuizRequest):
    try:
        quiz_data = generate_quiz_chain(request.sport, request.difficulty)
        return quiz_data
    except Exception as e:
        print(f"Error generating quiz: {e}")
        raise HTTPException(status_code=500, detail=str(e))
