from pydantic import BaseModel, Field


class UserCreate(BaseModel):
    name: str
    password: str
    role: str = "user"

class UserLogin(BaseModel):
    name: str
    password: str



class ExpenseCreate(BaseModel):
    amount: float = Field(gt=0)
    category: str = Field(min_length=2)
    description: str = Field(min_length=2)

    