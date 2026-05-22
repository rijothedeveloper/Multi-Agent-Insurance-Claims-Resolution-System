from sqlalchemy import Column, Integer, String
from app.database import Base

class Claim(Base):
    __tablename__ = "claims"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String)
    description = Column(String)
    claim_type = Column(String)
    status = Column(String)