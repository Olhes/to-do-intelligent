from sqlalchemy.orm import Session
from .models import User
from typing import Optional

class UserRepository:
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_email(self, email: str) -> Optional[User]:
        return self.db.query(User).filter(User.email == email).first()
    
    def get_by_provider_id(self, provider: str, provider_id: str) -> Optional[User]:
        return self.db.query(User).filter(
            User.provider == provider,
            User.provider_id == provider_id
        ).first()
    
    def create_user(self, user_data: dict) -> User:
        user = User(**user_data)
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user
    
    def verify_credentials(self, username: str, password: str) -> Optional[User]:
        # Aquí implementarías bcrypt para verificar el password
        return self.db.query(User).filter(User.username == username).first()