from sqlalchemy import Column, Integer, String, Float
from app.database import Base
class CreditCardTransaction(Base):
    __tablename__ = "credit_card_transactions"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float)
    time = Column(Float)
    v1=Column(Float)
    v2=Column(Float)
    v3=Column(Float)
    v4=Column(Float)
    v5=Column(Float)

    fraud=Column(Integer)

