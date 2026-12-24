import httpx
import json

OLLAMA_URL = "http://localhost:11434/api/chat"

MODEL = "qwen2.5:3b"


async def analyze_intent(user_input):

    system_prompt = """
    You are an expert Natural Language Understanding system.

    Analyze the user's request.

    Identify:

    1. Task category
    2. Main objective
    3. Important requirements
    4. Constraints
    5. Missing information

    Possible categories:

    - Image Generation
    - Web Development
    - Software Development
    - AI Agent Development
    - Data Analysis
    - Content Writing
    - Research
    - Other

    Return ONLY valid JSON.

    Format:

    {
        "category": "",
        "objective": "",
        "requirements": [],
        "constraints": [],
        "missing_information": []
    }
    """

    async with httpx.AsyncClient(timeout=120) as client:

        response = await client.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "messages": [
                    {
                        "role": "system",
                        "content": system_prompt
                    },
                    {
                        "role": "user",
                        "content": user_input
                    }
                ],
                "stream": False,
                "format": "json"
            }
        )

        response.raise_for_status()

        result = response.json()

        return json.loads(
            result["message"]["content"]
        )