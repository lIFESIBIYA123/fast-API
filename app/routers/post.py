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
   prefix="/posts",
   tags=["Posts"]
)
# replace app = FastAPI() with router = APIRouter()
# and also change the decoration @router to @router


@router.get("/", response_model=List[schemas.Post])
def test_post(db: Session = Depends(get_db)):
  posts = db.query(models.Post).all()
# def get_post():
  # cursor.execute("""SELECT * FROM posts""")
  # posts = cursor.fetchall()
  # print(posts)
  return posts

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.Post)
# def create_post(post: post, db: Session = Depends(get_db)):
def create_post(post: schemas.PostCreate, db: Session = Depends(get_db)):
   new_post = models.Post(**post.model_dump())
   db.add(new_post)
   db.commit()
   db.refresh(new_post)
   return new_post
# def create_post(post: post):
#   #to convert data into dictionary
#   # this way is safe for sql injections
#   cursor.execute("""INSERT INTO posts (title, content, published) VALUES (%s, %s, %s) RETURNING * """,
#                  (post.title, post.content, post.published))

#   new_post = cursor.fetchone()
#   conn.commit()
  # post_dict = post.dict()
  # post_dict = post.model_dump()
  # post_dict['id'] = randrange(0,1000000)
  # my_posts.append(post_dict)
  # return {"data":new_post}


@router.get("/{id}", response_model=schemas.Post)
def get_post(id: int, db: Session = Depends(get_db)):
  post = db.query(models.Post).filter(models.Post.id == id).first()

  # cursor.execute("""SELECT * FROM posts WHERE id = %s""", (str(id),))
  # post = cursor.fetchone()

  if not post:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} was not found")
  return  post


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int, db: Session = Depends(get_db)):
#find the index that has the specific id
  #  cursor.execute("""DELETE FROM posts WHERE id = %s RETURNING *""", (str(id),))
  #  deleted_post = cursor.fetchone()
  #  conn.commit()
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()

    if post is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post with ID {id} does not exist"
        )

    post_query.delete(synchronize_session=False)
    db.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)



@router.put("/{id}",response_model=schemas.Post)
def update_post(id: int, updated_post: schemas.PostCreate, db: Session = Depends(get_db)):

  #  cursor.execute("""UPDATE posts SET title = %s, content = %s, published = %s WHERE id = %s RETURNING *""",
  #                 (post.title, post.content, post.published, str(id)))
  #  updated_post = cursor.fetchone()
  #  conn.commit()
   post_query = db.query(models.Post).filter(models.Post.id == id)
   post = post_query.first()

   if post == None:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id: {id} does not exist")

   post_query.update(updated_post.model_dump(), synchronize_session=False)
   db.commit()
   return  post_query.first()
