from typing import Optional, List, TypedDict

class AgentState(TypedDict):
    messages: List[str]
    user_input: Optional[str]
    intent: Optional[str]
    name: Optional[str]
    email: Optional[str]
    platform: Optional[str]
    lead_captured: bool