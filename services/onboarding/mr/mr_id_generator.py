from typing import Optional
from uuid import uuid4


# Generate a unique MR ID in the format: MR-{12-char uppercase hex UUID}.
def generate_mr_id(phone_no: Optional[str] = None) -> str:
	return f"MR-{uuid4().hex[:12].upper()}"
