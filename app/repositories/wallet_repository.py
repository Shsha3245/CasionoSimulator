from sqlalchemy.orm import Session
from app.models.wallet import Wallet

class WalletRepository:
    def __init__(self,db:Session):
        self.db = db
    
    
    def add(self,wallet):
        self.db.add(wallet)

    def get_by_user_id(self,user_id):
        return self.db.query(Wallet).filter(Wallet.user_id == user_id).first()
    def get_by_wallet_id(self,wallet_id):
        return self.db.query(Wallet).filter(Wallet.wallet_id == wallet_id).first()
    def update_wallet(self,wallet_id,amount):
        wallet = self.get_by_wallet_id(wallet_id)
        if wallet:
            wallet.amount = amount
            return True
        return False