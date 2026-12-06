from app.repositories.transaction_repository import TransactionRepository
from app.models.transaction import Transaction
from sqlalchemy.orm import Session

class TransactionService:
    def __init__(self,db:Session):
        self.db = db
        self.transaction_repository = TransactionRepository(db)

    def create_transaction(self,wallet_id,amount,transaction_type):
        try:
            transaction = Transaction(wallet_id=wallet_id,amount=amount,transaction_type=transaction_type)
            self.transaction_repository.add(transaction)
            self.db.commit()
            return transaction
        except Exception:
            self.db.rollback()
            raise
    def get_wallet_transactions(self,wallet_id):
        transaction = self.transaction_repository.get_by_wallet_id(wallet_id)
        return transaction
    def get_transaction(self,transaction_id):
        transaction = self.transaction_repository.get_by_id(transaction_id)
        if not transaction:
            raise ValueError("İşlem bulunamadı")
        return transaction
    def delete_transaction(self,transaction_id):
        transaction = self.transaction_repository.get_by_id(transaction_id)
        if not transaction:
            raise ValueError("İşlem bulunamadı")
        try:
            transaction_deleted = self.transaction_repository.delete_transaction(transaction_id)
            self.db.commit()
            return True
        except Exception:
            self.db.rollback()
            raise