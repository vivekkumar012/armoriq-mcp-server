from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models, schemas, crud
from app.database import SessionLocal, engine


models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="ArmorIQ MCP Banking Server")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/account")
def create_account(account: schemas.AccountCreate, db: Session = Depends(get_db)):
    return crud.create_account(db, account.name)

@app.post("/deposit/{account_id}")
def deposit(account_id: int, req: schemas.DepositWithdraw, db: Session = Depends(get_db)):
    return crud.deposit(db, account_id, req.amount)

@app.post("/withdraw/{account_id}")
def withdraw(account_id: int, req: schemas.DepositWithdraw, db: Session = Depends(get_db)):
    try:
        return crud.withdraw(db, account_id, req.amount)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/balance/{account_id}")
def balance(account_id: int, db: Session = Depends(get_db)):
    account = db.query(models.Account).get(account_id)
    return {"balance": account.balance}

@app.get("/transactions/{account_id}")
def transactions(account_id: int, db: Session = Depends(get_db)):
    return db.query(models.Transaction).filter_by(account_id=account_id).all()
