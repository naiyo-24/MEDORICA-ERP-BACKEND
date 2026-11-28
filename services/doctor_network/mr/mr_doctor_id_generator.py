import re
from typing import Optional
from uuid import uuid4


# Generate a unique doctor ID in the pattern: {mr_id}-DOC-{12-char uppercase hex UUID}.
def generate_mr_doctor_id(mr_id: str, doctor_phone_no: Optional[str] = None) -> str:
	if mr_id is None or mr_id.strip() == "":
		raise ValueError("MR ID is required")

	normalized_mr_id = re.sub(r"[^A-Za-z0-9_-]", "", mr_id.strip())
	if normalized_mr_id == "":
		raise ValueError("MR ID must contain valid characters")

	return f"{normalized_mr_id}-DOC-{uuid4().hex[:12].upper()}"
