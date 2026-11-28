from typing import Optional
from uuid import uuid4


# Generate a unique ASM ID in the format: ASM-{12-char uppercase hex UUID}.
def generate_asm_id(phone_no: Optional[str] = None) -> str:
	return f"ASM-{uuid4().hex[:12].upper()}"
