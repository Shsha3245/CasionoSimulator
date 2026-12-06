from sqlalchemy.orm import Session
from app.models import User

class UserRepository:
    def __init__(self, db:Session):
        self.db = db
    def add(self,user):
        self.db.add(user)
    def getByMail(self,email):
        return self.db.query(User).filter(User.email == email).first()
    def getId(self,user_id):
        return self.db.query(User).filter(User.user_id == user_id).first()
    def deleteUser(self,user_id):
        user = self.getId(user_id)
        if user:
            self.db.delete(user)
            return True
        return False
    
