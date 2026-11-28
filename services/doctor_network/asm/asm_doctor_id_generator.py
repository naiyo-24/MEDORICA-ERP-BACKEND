import re
from typing import Optional
from uuid import uuid4


# Generate a unique doctor ID in the pattern: {asm_id}-DOC-{12-char uppercase hex UUID}.
def generate_asm_doctor_id(asm_id: str, doctor_phone_no: Optional[str] = None) -> str:
	if asm_id is None or asm_id.strip() == "":
		raise ValueError("ASM ID is required")

	normalized_asm_id = re.sub(r"[^A-Za-z0-9_-]", "", asm_id.strip())
	if normalized_asm_id == "":
		raise ValueError("ASM ID must contain valid characters")

	return f"{normalized_asm_id}-DOC-{uuid4().hex[:12].upper()}"
