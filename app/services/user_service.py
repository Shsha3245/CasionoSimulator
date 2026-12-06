from app.repositories.user_repository import UserRepository
from app.repositories.wallet_repository import WalletRepository
from app.models.user import User
from app.models.wallet import Wallet

from sqlalchemy.orm import Session

class UserService:
    def __init__(self, db:Session):
        self.db = db
        self.user_repository = UserRepository(db)
        self.wallet_repository = WalletRepository(db)

    def create_user(self, email, username, hashed_password):
        user = self.user_repository.getByMail(email)

        if user:
            raise ValueError("Bu mail kayıtlı")

        try:
            user = User(email=email,username=username,hashed_password=hashed_password)


            self.user_repository.add(user)
            self.db.flush()

            wallet = Wallet(user_id=user.user_id, balance=0)
            self.wallet_repository.add(wallet)

            self.db.commit()
            return user

        except Exception:
            self.db.rollback()
            raise

    def get_userEmail(self,email):
        user = self.user_repository.getByMail(email)
        if not user:
            raise ValueError("Kullanıcı bulunamadı")
        return user
    def get_userId(self,user_id):
        user = self.user_repository.getId(user_id)
        if not user:
            raise ValueError("Kullanıcı bulunamadı")
        return user
    def delete_user(self,user_id):
        user = self.user_repository.getId(user_id)
        if not user:
            raise ValueError("Kullanıcı bulunamaddı")
        try:
            user_deleted = self.user_repository.deleteUser(user_id)
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise
