
from langgraph.graph import StateGraph, START, END

from state import ReceptionistState

from nodes.intent import intent_node
from nodes.hotel_info import hotel_info_node
from nodes.booking import booking_node
from nodes.response import response_node


def route_intent(state):
    if state.get("intent") == "booking":
        return "booking"

    return "response"


builder = StateGraph(ReceptionistState)

builder.add_node("intent", intent_node)
builder.add_node("hotel_info", hotel_info_node)
builder.add_node("booking", booking_node)
builder.add_node("response", response_node)

builder.add_edge(START, "intent")
builder.add_edge("intent", "hotel_info")

builder.add_conditional_edges(
    "hotel_info",
    route_intent,
    {
        "booking": "booking",
        "response": "response",
    },
)

builder.add_edge("booking", END)
builder.add_edge("response", END)

app = builder.compile()


def get_receptionist_response(user_input, conversation_history=None):
    initial_state = {
        "user_input": user_input,
        "conversation_history": conversation_history or [],
    }

    result = app.invoke(initial_state)

    return result.get("response", "I'm sorry, could you please repeat that?")
