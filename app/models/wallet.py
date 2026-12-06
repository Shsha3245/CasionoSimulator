from app.database.base import Base
from sqlalchemy import Column,Float,Integer,ForeignKey

class Wallet(Base):
    __tablename__ = "wallets"
    wallet_id = Column(Integer,primary_key=True,index=True)
    user_id = Column(Integer,ForeignKey("users.user_id"), unique=True)
    balance = Column(Float,default=0)