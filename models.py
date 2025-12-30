from pydantic import BaseModel

class User(BaseModel):
    email: str

class TransactionCreate(BaseModel):
    user_id: int
    amount: float
    type: str

# class UserID(BaseModel):
#     Us