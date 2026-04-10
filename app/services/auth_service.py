from datetime import timedelta
from sqlalchemy.orm import Session
from ..core.security import verify_password, create_access_token, get_password_hash
from ..repositories.user_repository import UserRepository
from ..schemas.auth_schema import UserCreate, Token
from ..core.config import settings


class AuthService:
    def __init__(self, db: Session):
        self.db = db
        self.user_repo = UserRepository(db)

    def authenticate_user(self, username: str, password: str) -> Token:
        user = self.user_repo.get_user_by_username(username)
        if not user or not verify_password(password, user.hashed_password):
            return None

        access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
        access_token = create_access_token(
            data={"sub": user.username}, expires_delta=access_token_expires
        )
        return Token(access_token=access_token, token_type="bearer")

    def register_user(self, user_data: UserCreate) -> dict:
        # Verificar se usuário já existe
        existing_user = self.user_repo.get_user_by_username(user_data.username)
        if existing_user:
            raise ValueError("Username already registered")

        existing_email = self.user_repo.get_user_by_email(user_data.email)
        if existing_email:
            raise ValueError("Email already registered")

        # Criar usuário
        user_dict = user_data.model_dump()
        user = self.user_repo.create_user(user_dict)

        return {"message": "User created successfully", "user_id": user.id}

    def get_current_user(self, username: str):
        return self.user_repo.get_user_by_username(username)