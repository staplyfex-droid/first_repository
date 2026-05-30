from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from schemas import UserCreate
from database import SessionLocal, engine
from crud import create_user, get_user, get_all_users
import models
import uvicorn

app = FastAPI()
models.Base.metadata.create_all(bind=engine)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/create_user")
def create_users(user: UserCreate, db: Session = Depends(get_db)):
    return create_user(db, user)

@app.get("/get_user/{user_id}")
def read_users(user_id: int, db: Session = Depends(get_db)):
    user = get_user(db, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.get("/users")
def read_all_users(db: Session = Depends(get_db)):
    return get_all_users(db)

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)