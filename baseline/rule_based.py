def rule_based_triage(feedback: str) -> dict:
    text = feedback.lower()

    if any(word in text for word in ["crash", "error", "not working", "refund"]):
        return {
            "category": "Complaint",
            "urgency": "High",
            "action": "Escalate",
            "reasoning": "Critical failure keywords detected"
        }

    if any(word in text for word in ["please add", "feature", "would be nice"]):
        return {
            "category": "Feature Request",
            "urgency": "Medium",
            "action": "Forward",
            "reasoning": "Feature-related keywords detected"
        }

    if any(word in text for word in ["thanks", "love", "great"]):
        return {
            "category": "Praise",
            "urgency": "Low",
            "action": "Ignore",
            "reasoning": "Positive feedback detected"
        }

    return {
        "category": "Question",
        "urgency": "Low",
        "action": "Respond",
        "reasoning": "Default question handling"
    }
