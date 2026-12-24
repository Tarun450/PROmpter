from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from history import save_prompt

from analyzer import analyze_intent
from architect import select_architecture
from generator import generate_prompt
from evaluator import evaluate_prompt


app = FastAPI(
    title="PROmpter API",
    description="AI-powered prompt engineering system",
    version="1.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)


class PromptRequest(BaseModel):

    text: str


@app.get("/")
def home():

    return {
        "message": "PROmpter API is running"
    }


@app.post("/generate")
async def generate(request: PromptRequest):

    if not request.text.strip():
        raise HTTPException(
            status_code=400,
            detail="Input cannot be empty"
        )

    try:
        # 1. Understand the request
        analysis = await analyze_intent(request.text)

        # 2. Select prompt structure
        architecture = select_architecture(
            analysis["category"]
        )

        # 3. Generate professional prompt
        prompt = await generate_prompt(
            analysis,
            architecture
        )

        # 4. Evaluate the result
        evaluation = evaluate_prompt(prompt)

        # 5. Save prompt history
        save_prompt(
            request.text,
            prompt,
            analysis["category"]
        )

        return {
            "success": True,
            "category": analysis["category"],
            "analysis": analysis,
            "generated_prompt": prompt,
            "evaluation": evaluation
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Prompt generation failed. Check the backend logs."
        ) from error