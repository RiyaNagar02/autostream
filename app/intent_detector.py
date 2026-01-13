def detect_intent(user_message: str) -> str:
    message = user_message.lower()

    # 1. Casual greeting
    greetings = ["hi", "hello", "hey", "good morning", "good evening"]
    if any(greet in message for greet in greetings):
        return "GREETING"

    # 2. High-intent lead
    high_intent_keywords = [
        "sign up",
        "signup",
        "get started",
        "buy",
        "purchase",
        "i want to try",
        "i want to use",
        "subscribe"
    ]
    if any(keyword in message for keyword in high_intent_keywords):
        return "HIGH_INTENT"

    # 3. Product or pricing inquiry
    product_keywords = [
        "price",
        "pricing",
        "plan",
        "features",
        "cost",
        "subscription"
    ]
    if any(keyword in message for keyword in product_keywords):
        return "PRODUCT_QUERY"

    return "UNKNOWN"
