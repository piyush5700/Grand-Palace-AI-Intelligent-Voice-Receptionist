
from typing import TypedDict, List, Dict, Any


class ReceptionistState(TypedDict, total=False):

    user_input: str

    intent: str

    hotel_context: str

    conversation_history: List[Dict[str, Any]]

    response: str
