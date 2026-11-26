from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text, UniqueConstraint, func

from db import Base


# Store chemist shop network details managed by an MR.
class MRChemistShopNetwork(Base):
	__tablename__ = "mr_chemist_shop_network"
	__table_args__ = (
		UniqueConstraint("mr_id", "phone_no", name="uq_mr_chemist_shop_phone"),
	)

	id = Column(Integer, primary_key=True, index=True)
	shop_id = Column(String(64), unique=True, nullable=False, index=True)
	mr_id = Column(String(32), ForeignKey("medical_representatives.mr_id"), nullable=False, index=True)
	shop_name = Column(String(255), nullable=False)
	address = Column(Text, nullable=True)
	phone_no = Column(String(20), nullable=False, index=True)
	email = Column(String(255), nullable=True)
	description = Column(Text, nullable=True)
	photo = Column(Text, nullable=True)
	bank_passbook_photo = Column(Text, nullable=True)
	is_active = Column(Boolean, default=True, server_default="true", nullable=False)
	created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
	updated_at = Column(
		DateTime(timezone=True),
		server_default=func.now(),
		onupdate=func.now(),
		nullable=False,
	)
