from sqlalchemy.orm import Session
from app.models.transaction import Transaction

class TransactionRepository:
    def __init__(self,db:Session):
        self.db = db

    def add(self,transaction):
        self.db.add(transaction)

    def get_by_wallet_id(self,wallet_id):
        return self.db.query(Transaction).filter(Transaction.wallet_id == wallet_id).all()
    def get_by_id(self,transaction_id):
        return self.db.query(Transaction).filter(Transaction.transaction_id == transaction_id).first()
    def delete_transaction(self,transaction_id):
        transaction = self.get_by_id(transaction_id)
        if transaction:
            self.db.delete(transaction)
            return True
        return False