from typing import Optional
from uuid import uuid4


# Generate a unique Distributor ID in the format: DIST-{12-char uppercase hex UUID}.
def generate_distributor_id(phone_no: Optional[str] = None) -> str:
	return f"DIST-{uuid4().hex[:12].upper()}"
