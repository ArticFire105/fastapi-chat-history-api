from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

import crud
import models
import schemas

from database import Base, engine, get_db

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.post(
    "/chats",
    response_model=schemas.ChatResponse
)
def create_chat(
    chat: schemas.ChatCreate,
    db: Session = Depends(get_db)
):
    return crud.create_chat(db, chat)


@app.get(
    "/chats",
    response_model=list[schemas.ChatResponse]
)
def get_all_chats(
    db: Session = Depends(get_db)
):
    return crud.get_all_chats(db)


@app.post(
    "/chats/{chat_id}/messages",
    response_model=schemas.MessageResponse
)
def create_message(
    chat_id: int,
    message: schemas.MessageCreate,
    db: Session = Depends(get_db)
):
    return crud.create_message(db, chat_id, message)


@app.get(
    "/chats/{chat_id}/messages",
    response_model=list[schemas.MessageResponse]
)
def get_chat_messages(
    chat_id: int,
    db: Session = Depends(get_db)
):
    return crud.get_chat_messages(db, chat_id)


@app.delete("/chats/{chat_id}")
def delete_chat(
    chat_id: int,
    db: Session = Depends(get_db)
):
    return crud.delete_chat(db, chat_id)