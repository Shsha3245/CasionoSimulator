from fastapi import FastAPI
from app.database.base import Base
from app.database.database import engine
from app.models.transaction import Transaction
from app.models.user import User
from app.models.wallet import Wallet

Base.metadata.create_all(bind=engine)

app = FastAPI(title="CAsino simulator")

@app.get("/")
def root():
    return {"message":"Casinıo api is running"}