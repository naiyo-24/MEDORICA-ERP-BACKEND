from uuid import uuid4


# Generate a unique Visual Ad ID in the format: AD-{12-char uppercase hex UUID}.
def generate_visual_ad_id(db_session=None) -> str:
	return f"AD-{uuid4().hex[:12].upper()}"
