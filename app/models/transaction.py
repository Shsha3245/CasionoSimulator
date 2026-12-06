from app.database.base import Base
from sqlalchemy import Column,Float,ForeignKey,Integer,String
class Transaction(Base):
    __tablename__ = "transactions"
    transaction_id = Column(Integer,primary_key=True,index=True)
    wallet_id = Column(Integer,ForeignKey("wallets.wallet_id"))
    amount = Column(Float,nullable=False)
    transaction_type = Column(String,nullable=False)