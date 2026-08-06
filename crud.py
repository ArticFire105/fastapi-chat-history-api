from fastapi import HTTPException
from sqlalchemy.orm import Session

import models
import schemas


def create_chat(db: Session, chat: schemas.ChatCreate):
    db_chat = models.ChatSession(
        title=chat.title
    )

    db.add(db_chat)
    db.commit()
    db.refresh(db_chat)

    return db_chat


def get_all_chats(db: Session):
    return db.query(models.ChatSession).all()


def create_message(
    db: Session,
    chat_id: int,
    message: schemas.MessageCreate
):
    chat = db.get(models.ChatSession, chat_id)

    if chat is None:
        raise HTTPException(
            status_code=404,
            detail="Chat not found"
        )

    db_message = models.Message(
        chat_id=chat_id,
        role=message.role,
        content=message.content
    )

    db.add(db_message)
    db.commit()
    db.refresh(db_message)

    return db_message


def get_chat_messages(
    db: Session,
    chat_id: int
):
    chat = db.get(models.ChatSession, chat_id)

    if chat is None:
        raise HTTPException(
            status_code=404,
            detail="Chat not found"
        )

    return chat.messages


def delete_chat(
    db: Session,
    chat_id: int
):
    chat = db.get(models.ChatSession, chat_id)

    if chat is None:
        raise HTTPException(
            status_code=404,
            detail="Chat not found"
        )

    db.delete(chat)
    db.commit()

    return {"message": "Chat deleted successfully"}