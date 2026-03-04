from pydantic import BaseModel, EmailStr, Field, field_validator
from datetime import datetime
from typing import Optional
class User(BaseModel):
    id: int
    username: str = Field(..., min_length=3, max_length=20)
    email: EmailStr
    age: int = Field(..., ge=18, le=100)
    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.now)

    @field_validator("username")
    @classmethod
    def validate_username(cls, value):
        if any(char.isdigit() for char in value):
            raise ValueError("Username must not contain numbers")
        return value
if __name__ == "__main__":
    try:
        user = User(
            id=1,
            username="yasmine",
            email="yasminetteham@example.com",
            age=23
        )
        print("User created successfully:")
        print(user.model_dump())
    except Exception as e:
        print("Validation error:", e)