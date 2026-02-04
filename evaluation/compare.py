def compare_results(baseline, llm):
    diffs = {}

    for key in ["category", "urgency", "action"]:
        diffs[key] = baseline[key] != llm[key]

    return diffs
