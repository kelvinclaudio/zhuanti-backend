# schemas.py
from datetime import datetime
from pydantic import BaseModel, EmailStr


# ---------- User ----------
class UserBase(BaseModel):
    email: EmailStr
    username: str


class UserCreate(UserBase):
    password: str


class UserOut(UserBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True  # Pydantic v2


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


# ---------- Auth ----------
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    user_id: int | None = None


# ---------- Problems ----------
class ProblemBase(BaseModel):
    title: str
    description: str
    difficulty: str | None = None
    topic: str | None = None


class ProblemOut(ProblemBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


# ---------- Submissions ----------
class SubmissionCreate(BaseModel):
    problem_id: int
    code: str


class SubmissionOut(BaseModel):
    id: int
    problem_id: int
    user_id: int
    is_correct: bool
    score: int | None = None
    feedback: str | None = None
    created_at: datetime

    class Config:
        from_attributes = True
