import json

KB_PATH = "data/knowledge_base.json"

def load_knowledge_base():
    try:
        with open(KB_PATH, "r") as f:
            return json.load(f)
    except Exception as e:
        print("Error loading KB:", e)
        return {}

def answer_product_query(user_message: str) -> str:
    kb = load_knowledge_base()
    if not kb:
        return "Sorry, I cannot access pricing details right now."

    pricing = kb.get("pricing", {})
    policies = kb.get("policies", {})

    user_message = user_message.lower()

    # Specific plan requested
    if "basic" in user_message and "basic_plan" in pricing:
        plan = pricing["basic_plan"]
        support = policies.get("support", {}).get("basic_plan", "")
        return (
            f"Basic Plan costs {plan['price']}. "
            f"It allows {plan['videos_per_month']} videos/month "
            f"with {plan['resolution']} resolution. "
            f"Support: {support}"
        )

    if "pro" in user_message and "pro_plan" in pricing:
        plan = pricing["pro_plan"]
        features = ", ".join(plan.get("features", []))
        support = policies.get("support", {}).get("pro_plan", "")
        return (
            f"Pro Plan costs {plan['price']}. "
            f"It allows {plan['videos_per_month']} videos/month "
            f"with {plan['resolution']} resolution. "
            f"Features: {features}. Support: {support}"
        )

    # Generic pricing fallback
    basic_plan = pricing.get("basic_plan", {})
    pro_plan = pricing.get("pro_plan", {})
    refund = policies.get("refund_policy", "No refund policy available.")
    basic_support = policies.get("support", {}).get("basic_plan", "")
    pro_support = policies.get("support", {}).get("pro_plan", "")
    pro_features = ", ".join(pro_plan.get("features", []))

    return (
        f"We offer two plans:\n"
        f"• Basic Plan: {basic_plan.get('price', 'N/A')} – "
        f"{basic_plan.get('videos_per_month', 'N/A')} videos/month, "
        f"{basic_plan.get('resolution', 'N/A')}. Support: {basic_support}\n"
        f"• Pro Plan: {pro_plan.get('price', 'N/A')} – "
        f"{pro_plan.get('videos_per_month', 'N/A')} videos/month, "
        f"{pro_plan.get('resolution', 'N/A')}. Features: {pro_features}. Support: {pro_support}\n"
        f"Refund policy: {refund}"
    )
