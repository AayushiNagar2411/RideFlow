ALLOWED_TRANSITIONS = {
    "requested": ["accepted", "cancelled"],
    "accepted": ["completed"],
    "completed": [],
    "cancelled": []
}

def is_valid_transition(current_status: str, new_status: str) -> bool:
    return new_status in ALLOWED_TRANSITIONS[current_status]