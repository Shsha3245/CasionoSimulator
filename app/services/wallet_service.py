from app.repositories.wallet_repository import WalletRepository
from sqlalchemy.orm import Session
from app.repositories.transaction_repository import TransactionRepository
from app.models.transaction import Transaction


class WalletService:
    def __init__(self, db: Session):
        self.db = db
        self.wallet_repository = WalletRepository(db)
        self.transaction_repository = TransactionRepository(db)

    def get_wallet(self, user_id):
        wallet = self.wallet_repository.get_by_user_id(user_id)

        if not wallet:
            raise ValueError("Cüzdan bulunamadı")

        return wallet

    def get_balance(self, user_id):
        wallet = self.get_wallet(user_id)
        return wallet.balance

    def update_balance(self, wallet_id, balance):
        if balance < 0:
            raise ValueError("Bakiye negatif olamaz")

        try:
            wallet = self.wallet_repository.get_by_wallet_id(wallet_id)

            if not wallet:
                raise ValueError("Cüzdan bulunamadı")

            self.wallet_repository.update_wallet(wallet_id, balance)
            self.db.commit()

            return wallet

        except Exception:
            self.db.rollback()
            raise

    def deposit(self, user_id, amount):
        try:
            if amount <= 0:
                raise ValueError("Yatırılacak tutar sıfırdan büyük olmalıdır")

            wallet = self.get_wallet(user_id)
            new_balance = wallet.balance + amount

            self.wallet_repository.update_wallet(wallet.wallet_id, new_balance)
            transaction = Transaction(wallet_id=wallet.wallet_id,amount=amount,transaction_type="deposit")
            self.transaction_repository.add(transaction)
            self.db.commit()

            return new_balance

        except Exception:
            self.db.rollback()
            raise

    def withdraw(self, user_id, amount):
        try:
            if amount <= 0:
                raise ValueError("Çekilecek tutar sıfırdan büyük olmalıdır")

            wallet = self.get_wallet(user_id)

            if wallet.balance < amount:
                raise ValueError("Yetersiz bakiye")

            new_balance = wallet.balance - amount

            self.wallet_repository.update_wallet(wallet.wallet_id, new_balance)
            transaction = Transaction(wallet_id=wallet.wallet_id,amount=amount,transaction_type="withdraw")
            self.transaction_repository.add(transaction)
            self.db.commit()

            return new_balance

        except Exception:
            self.db.rollback()
            raise