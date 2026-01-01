from pydantic import BaseModel

class User(BaseModel):
    email: str
    password: str

class Balance(BaseModel):
    user_id: int
    email: str
    password: str

class TransactionCreate(BaseModel):
    user_id: int
    email: str
    password: str
    amount: float
    type: str

class Income(BaseModel):
    user_id: int
    email: str
    password: str

class Expense(BaseModel):
    user_id: int
    email: str
    password: str