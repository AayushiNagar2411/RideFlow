from pwdlib import PasswordHash
ALLOWED_TRANSITIONS = {
    "requested": ["accepted", "cancelled"],
    "accepted": ["completed"],
    "completed": [],
    "cancelled": []
}

def is_valid_transition(current_status: str, new_status: str) -> bool:
    return new_status in ALLOWED_TRANSITIONS[current_status]

password_hashing = PasswordHash.recommended()


def hash_password(password: str) -> str:
    return password_hashing.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hashing.verify(plain_password, hashed_password)