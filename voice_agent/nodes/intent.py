import re


BOOKING_KEYWORDS = [
    "book a room",
    "book a hotel",
    "booking",
    "reservation",
    "reserve a room",
    "reserve a table",
    "make a reservation",
    "room availability",
    "available rooms",
    "check in",
    "check-in",
    "check out",
    "check-out",
]


def intent_node(state):
    user_input = state.get("user_input", "").lower().strip()
    history = state.get("conversation_history", [])

    # Detect an explicit booking request.
    if any(keyword in user_input for keyword in BOOKING_KEYWORDS):
        return {"intent": "booking"}

    # Continue a booking when the receptionist has just asked
    # for booking information and the guest gives a short answer.
    if history:
        last_assistant_message = ""

        for message in reversed(history):
            if message.get("role") == "assistant":
                last_assistant_message = message.get("content", "").lower()
                break

        booking_questions = [
            "check-in",
            "check in",
            "check-out",
            "check out",
            "number of guests",
            "how many guests",
            "room type",
            "full name",
            "your name",
        ]

        is_booking_followup = any(
            phrase in last_assistant_message
            for phrase in booking_questions
        )

        is_short_answer = (
            len(user_input.split()) <= 8
            and not re.search(
                r"\b(weather|news|joke|music|restaurant|pool|wifi|"
                r"facility|facilities|how are you|who are you)\b",
                user_input,
            )
        )

        if is_booking_followup and is_short_answer:
            return {"intent": "booking"}

    return {"intent": "general"}
