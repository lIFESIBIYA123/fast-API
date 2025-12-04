





#*************************************************************
# CREATE USERS PATHS
#*************************************************************

# @router.post("/users", status_code=status.HTTP_201_CREATED, response_model=schemas.UserOut)
# def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
#    # 1. Hash the password - user.password
#    hashed_password = pwd_context.hash(user.password)
#    pwd_context.verify(plain_password, hashed_password)
#    user.password = hashed_password

#    new_user = models.User(**user.model_dump())
#    db.add(new_user)
#    db.commit()
#    db.refresh(new_user)
#    return new_user

from app import models, schemas
from fastapi import FastAPI, Response, status,HTTPException, Depends, APIRouter
from fastapi.params import Body
from random import randrange
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from .. import models, schemas, utils
from ..database import engine, get_db
from sqlalchemy.orm import Session
from typing import Optional, List
from passlib.context import CryptContext

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)
# replace app = FastAPI() with router = APIRouter()
# and also change the decoration @router to @router

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    # 1. Hash the password
    hashed_password = utils.hash(user.password)

    # 2. Create a new user object
    new_user = models.User(
        email=user.email,
        password=hashed_password
    )

    # 3. Save to DB
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@router.get("/{id}", response_model=schemas.UserOut)
def get_user(id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id).first()
    print(user)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"user with id: {id} does not exist"
        )

    return user
