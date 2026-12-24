import json
import os
HISTORY_FILE = "prompts_history.json"
from datetime import datetime

HISTORY_FILE = "prompts_history.json"


def save_prompt(user_input, generated_prompt, category):

    if os.path.exists(HISTORY_FILE):

        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            history = json.load(file)

    else:
        history = []

    record = {
        "timestamp": datetime.now().isoformat(),
        "user_input": user_input,
        "category": category,
        "generated_prompt": generated_prompt
    }

    history.append(record)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:

        json.dump(
            history,
            file,
            indent=4,
            ensure_ascii=False
        )