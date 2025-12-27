from pydantic import BaseModel

class AccountCreate(BaseModel):
    name: str

class DepositWithdraw(BaseModel):
    amount: float
