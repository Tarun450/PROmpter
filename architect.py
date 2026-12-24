def select_architecture(category):

    architectures = {
        "Image Generation": {
            "sections": [
                "Subject",
                "Visual Style",
                "Composition",
                "Lighting",
                "Color Palette",
                "Quality Requirements"
            ]
        },

        "Web Development": {
            "sections": [
                "Role",
                "Project Objective",
                "Technology Stack",
                "Features",
                "UI Requirements",
                "Expected Output"
            ]
        },

        "AI Agent Development": {
            "sections": [
                "Agent Role",
                "Objective",
                "Tools",
                "Workflow",
                "Decision Making",
                "Constraints"
            ]
        },

        "Data Analysis": {
            "sections": [
                "Objective",
                "Dataset",
                "Analysis Requirements",
                "Methods",
                "Expected Results"
            ]
        },

        "Content Writing": {
            "sections": [
                "Role",
                "Audience",
                "Purpose",
                "Tone",
                "Content Structure",
                "Output Format"
            ]
        }
    }

    return architectures.get(
        category,
        {
            "sections": [
                "Role",
                "Objective",
                "Requirements",
                "Constraints",
                "Expected Output"
            ]
        }
    )