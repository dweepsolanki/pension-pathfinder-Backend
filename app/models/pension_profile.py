from sqlalchemy import Column, Integer, Float, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
import uuid

from app.db.base import Base

class PensionProfile(Base):
    __tablename__ = "pension_profiles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)

    monthly_contribution = Column(Integer, nullable=False)
    retirement_age = Column(Integer, default=60)
    expected_return = Column(Float, default=0.10)

    current_corpus = Column(Float, default=0)
    projected_corpus = Column(Float, default=0)
    readiness_score = Column(Float, default=0)