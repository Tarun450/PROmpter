def evaluate_prompt(prompt):

    checks = {

        "has_objective": "objective" in prompt.lower(),

        "has_requirements": "requirement" in prompt.lower(),

        "has_output": "output" in prompt.lower(),

        "has_constraints": "constraint" in prompt.lower()

    }

    score = sum(checks.values())

    percentage = int(
        (score / len(checks)) * 100
    )

    return {
        "score": percentage,
        "checks": checks
    }