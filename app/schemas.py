from pydantic import BaseModel
from app.models import UserRole


class User(BaseModel):
    username: str
    role: UserRole