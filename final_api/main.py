import os
from typing import Any, Dict, List
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import psycopg2
from psycopg2.extras import RealDictCursor

load_dotenv()

app = FastAPI(title="Final API (Notes + Todos + Contacts)")


def get_conn():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        port=int(os.getenv("DB_PORT", "5432")),
        dbname=os.getenv("DB_NAME", "apidb"),
        user=os.getenv("DB_USER", "apiuser"),
        password=os.getenv("DB_PASS", "apipass"),
    )


@app.get("/")
def root():
    return {"message": "Final API is running"}


# ---------- Task 1: Notes ----------
class NoteIn(BaseModel):
    text: str


@app.post("/notes")
def create_note(note: NoteIn) -> Dict[str, Any]:
    if not note.text.strip():
        raise HTTPException(status_code=400, detail="text cannot be empty")
    with get_conn() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("INSERT INTO notes (text) VALUES (%s) RETURNING id, text;", (note.text,))
            row = cur.fetchone()
            conn.commit()
    return row


@app.get("/notes")
def list_notes() -> List[Dict[str, Any]]:
    with get_conn() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT id, text FROM notes ORDER BY id ASC;")
            return cur.fetchall()


# ---------- Task 2: Todos ----------
class TodoIn(BaseModel):
    title: str


@app.post("/todos")
def create_todo(todo: TodoIn) -> Dict[str, Any]:
    if not todo.title.strip():
        raise HTTPException(status_code=400, detail="title cannot be empty")
    with get_conn() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(
                "INSERT INTO todos (title) VALUES (%s) RETURNING id, title, is_done;",
                (todo.title,)
            )
            row = cur.fetchone()
            conn.commit()
    return row


@app.get("/todos")
def list_todos() -> List[Dict[str, Any]]:
    with get_conn() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT id, title, is_done FROM todos ORDER BY id ASC;")
            return cur.fetchall()


# ---------- Task 3: Contacts ----------
class ContactIn(BaseModel):
    name: str
    email: str


@app.post("/contacts")
def create_contact(contact: ContactIn) -> Dict[str, Any]:
    if not contact.name.strip():
        raise HTTPException(status_code=400, detail="name cannot be empty")
    if not contact.email.strip():
        raise HTTPException(status_code=400, detail="email cannot be empty")
    with get_conn() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(
                "INSERT INTO contacts (name, email) VALUES (%s, %s) RETURNING id, name, email;",
                (contact.name, contact.email)
            )
            row = cur.fetchone()
            conn.commit()
    return row


@app.get("/contacts")
def list_contacts() -> List[Dict[str, Any]]:
    with get_conn() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT id, name, email FROM contacts ORDER BY id ASC;")
            return cur.fetchall()
