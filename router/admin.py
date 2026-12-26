from fastapi import FastAPI, APIRouter, Depends, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from database import SessionLocal
from datetime import timedelta, datetime, timezone
from typing import Annotated
from models import Users
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from jose import jwt, JWTError
from models import Todos
from router.auth import get_current_user

router = APIRouter()


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]


# @router.get("/admin/todo")
# def read_all(user: user_dependency, db: db_dependency):

#     if user is None or user.get("role") != "admin":
#         raise HTTPException(status_code=401, detail="Failed Authentication")

#     return db.query(Todos).all()


@router.get("/admin/todo")
def read_all(user: user_dependency, db: db_dependency):

    todos = db.query(Todos).all()

    if user is None or user.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")

    return todos


@router.delete("/admin/delete/{todo_id}")
def delete_todos_admin(user: user_dependency, db: db_dependency, todo_id: int):

    if user is None or user.get("role") != "admin":
        raise HTTPException(status_code=401, detail="Failed Authentication")

    todo = db.query(Todos).filter(Todos.id == todo_id).first()

    if todo is None:
        raise HTTPException(status_code=404, detail="To do not found")

    db.query(Todos).filter(Todos.id == todo_id).delete()

    db.commit()

    return JSONResponse(
        status_code=201, content={"message": "To do deleted succesfully"}
    )
