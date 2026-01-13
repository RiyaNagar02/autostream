from app.intent_detector import detect_intent
from app.rag import answer_product_query
from app.lead_manager import next_lead_question
from tools.lead_capture import mock_lead_capture
import re


def intent_node(state):
    # If lead process has started, DO NOT change intent
    if state["name"] or state["intent"] == "HIGH_INTENT":
        state["intent"] = "HIGH_INTENT"
        return state

    user_input = state["user_input"] or ""
    state["intent"] = detect_intent(user_input)
    return state


def product_node(state):
    user_msg = state["user_input"] or ""
    user_msg_clean = re.sub(r'[^\w\s]', '', user_msg.lower())

    # 1️⃣ Pricing question
    pricing_keywords = ["price", "pricing", "plan", "plans", "cost", "features"]
    if any(k in user_msg_clean for k in pricing_keywords):
        answer = answer_product_query(user_msg)
        # Combine pricing answer with follow-up question as a single message
        combined_response = answer + "\n\nWould you like to try one of these plans?"
        state["messages"].append(combined_response)
        return state

    # 2️⃣ High intent detection
    high_intent_keywords = ["try", "pro", "yes", "sure", "okay", "sign up", "get started"]
    if any(k in user_msg_clean for k in high_intent_keywords):
        state["intent"] = "HIGH_INTENT"
        state["messages"].append("Great! May I have your name?")
        return state

    # 3️⃣ Fallback
    state["messages"].append("How can I help you today?")
    return state


def lead_node(state):
    user_input = (state["user_input"] or "").strip()

    # STEP 1: Name
    if not state["name"]:
        if "name is" in user_input.lower() or len(user_input.split()) <= 3:
            name = user_input.replace("my name is", "").replace("name is", "").strip().title()
            if name:
                state["name"] = name
                state["messages"].append("Thanks! What is your email?")
            else:
                state["messages"].append("Could you please tell me your name?")
        else:
            state["messages"].append("Great! May I have your name?")
        return state

    # STEP 2: Email
    if not state["email"]:
        if "@" in user_input:
            state["email"] = user_input
            state["messages"].append("Which platform do you create content on?")
        else:
            state["messages"].append("Please share your email address.")
        return state

    # STEP 3: Platform
    if not state["platform"]:
        state["platform"] = user_input
        # Move to capture step immediately
        if not state["lead_captured"]:
            mock_lead_capture(state["name"], state["email"], state["platform"])
            state["lead_captured"] = True
            state["messages"].append("Thanks! Your details have been shared with our team.")
        return state

    # If all complete, confirm
    if state["lead_captured"]:
        state["messages"].append("Is there anything else I can help you with?")

    return state