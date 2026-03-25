def evaluate_response(response):
    if "I don't know" in response:
        return "low"
    elif len(response) < 20:
        return "medium"
    else:
        return "good"