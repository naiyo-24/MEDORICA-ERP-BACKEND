from uuid import uuid4


# Generate a unique appointment ID in the pattern: APT-{12-char uppercase hex UUID}.
def generate_mr_appointment_id() -> str:
    return f"APT-{uuid4().hex[:12].upper()}"
