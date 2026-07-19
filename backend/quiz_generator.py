from pydantic import BaseModel, Field
from typing import List, Dict
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

# Define Output Schema using Pydantic
class QuestionSchema(BaseModel):
    question: str = Field(description="The quiz question")
    options: Dict[str, str] = Field(description="A dictionary with keys A, B, C, D and string values for options")
    correct_answer: str = Field(description="The key of the correct option (A, B, C, or D)")
    explanation: str = Field(description="A short explanation under 40 words for why the answer is correct")

class QuizSchema(BaseModel):
    sport: str = Field(description="The requested sport")
    difficulty: str = Field(description="The requested difficulty level")
    questions: List[QuestionSchema] = Field(description="List of exactly 4-5 multiple choice questions")

# Initialize JSON parser based on Pydantic schema
quiz_parser = JsonOutputParser(pydantic_object=QuizSchema)

# Define the Prompt Template
quiz_prompt_template = PromptTemplate(
    template="""You are an expert sports analyst. 
Generate ONLY factually correct multiple-choice questions.
Use ONLY the retrieved knowledge provided below in the Context section. 
If web search information exists in the context, prioritize it for the latest facts.
Generate fresh questions every time. Never invent records. If the context doesn't contain enough information to generate 4-5 questions for the requested difficulty, use whatever is there to make as many accurate questions as possible, but try for 4-5.

Difficulty = {difficulty}
Sport = {sport}

Rules:
* No repeated questions
* Four options (A, B, C, D)
* One correct answer
* Plausible distractors
* Explanation under 40 words
* Social-media friendly

Context from Database and Web Search:
{context}

{format_instructions}
""",
    input_variables=["sport", "difficulty", "context"],
    partial_variables={"format_instructions": quiz_parser.get_format_instructions()}
)
