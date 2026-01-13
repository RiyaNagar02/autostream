from app.graph import build_graph


def main():
    graph = build_graph()

    # Separate user_input from messages to avoid processing agent responses
    state = {
        "messages": [],
        "user_input": None,
        "intent": None,
        "name": None,
        "email": None,
        "platform": None,
        "lead_captured": False
    }

    print("AutoStream Agent is live. Type 'exit' to quit.\n")

    while True:
        user_input = input("User: ")
        if user_input.lower() == "exit":
            break

        state["user_input"] = user_input
        state["messages"].append(user_input)

        state = graph.invoke(state)

        # Print the last agent message
        if state["messages"]:
            print("Agent:", state["messages"][-1])

        # Reset intent for next turn (unless in lead capture flow)
        if state["intent"] != "HIGH_INTENT" or state["lead_captured"]:
            state["intent"] = None


if __name__ == "__main__":
    main()