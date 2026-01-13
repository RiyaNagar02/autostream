class LeadState:
    def __init__(self):
        self.name = None
        self.email = None
        self.platform = None

    def is_complete(self):
        return self.name and self.email and self.platform

def next_lead_question(lead_state: LeadState) -> str:
    if not lead_state.name:
        return "Great! May I have your name?"
    if not lead_state.email:
        return "Thanks. Could you share your email address?"
    if not lead_state.platform:
        return "Which platform do you create content on? (YouTube, Instagram, etc.)"
    return ""
