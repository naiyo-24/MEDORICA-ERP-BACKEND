from typing import Optional
from uuid import uuid4


# Generate a unique chemist shop ID in the pattern: SHOP-{12-char uppercase hex UUID}.
def generate_asm_chemist_shop_id(phone_no: Optional[str] = None) -> str:
	return f"SHOP-{uuid4().hex[:12].upper()}"
