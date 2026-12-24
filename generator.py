import httpx

OLLAMA_URL = "http://localhost:11434/api/chat"

MODEL = "qwen2.5:3b"


async def generate_prompt(analysis, architecture):

    system_prompt = f"""
    You are PROmpter, a professional AI Prompt Engineer.

    Your job is to convert ordinary human language
    into precise, effective and actionable AI prompts.

    Follow these rules:

    1. Preserve the original user's intention.
    2. Improve clarity and specificity.
    3. Remove ambiguity where possible.
    4. Do not invent user requirements.
    5. Add relevant professional instructions.
    6. Avoid unnecessary repetition.
    7. Use the appropriate structure for the task.

    IMPORTANT:

    If essential information is missing, use
    clearly marked placeholders instead of
    inventing details.

    If the task cannot be meaningfully completed
    without clarification, indicate that clarification
    is required.

    ANALYSIS:

    {analysis}

    REQUIRED PROMPT STRUCTURE:

    {architecture}

    Return only the final generated prompt.
    """

    async with httpx.AsyncClient(timeout=180) as client:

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
                        "content": analysis["objective"]
                    }
                ],
                "stream": False
            }
        )

        response.raise_for_status()

        result = response.json()

        return result["message"]["content"]