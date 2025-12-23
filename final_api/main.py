import os
import sqlite3
from typing import Any, Dict, List
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

load_dotenv()

app = FastAPI(title="Final API (Notes + Todos + Contacts)")

DB_PATH = os.getenv("DB_PATH", "api.db")


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_conn() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS todos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                is_done INTEGER NOT NULL DEFAULT 0
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS contacts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL
            )
        """)
        conn.commit()


init_db()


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
        cur = conn.execute("INSERT INTO notes (text) VALUES (?)", (note.text,))
        conn.commit()
        return {"id": cur.lastrowid, "text": note.text}


@app.get("/notes")
def list_notes() -> List[Dict[str, Any]]:
    with get_conn() as conn:
        cur = conn.execute("SELECT id, text FROM notes ORDER BY id ASC")
        return [dict(row) for row in cur.fetchall()]


# ---------- Task 2: Todos ----------
class TodoIn(BaseModel):
    title: str


@app.post("/todos")
def create_todo(todo: TodoIn) -> Dict[str, Any]:
    if not todo.title.strip():
        raise HTTPException(status_code=400, detail="title cannot be empty")
    with get_conn() as conn:
        cur = conn.execute("INSERT INTO todos (title) VALUES (?)", (todo.title,))
        conn.commit()
        return {"id": cur.lastrowid, "title": todo.title, "is_done": False}


@app.get("/todos")
def list_todos() -> List[Dict[str, Any]]:
    with get_conn() as conn:
        cur = conn.execute("SELECT id, title, is_done FROM todos ORDER BY id ASC")
        return [{**dict(row), "is_done": bool(row["is_done"])} for row in cur.fetchall()]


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
        cur = conn.execute("INSERT INTO contacts (name, email) VALUES (?, ?)", (contact.name, contact.email))
        conn.commit()
        return {"id": cur.lastrowid, "name": contact.name, "email": contact.email}


@app.get("/contacts")
def list_contacts() -> List[Dict[str, Any]]:
    with get_conn() as conn:
        cur = conn.execute("SELECT id, name, email FROM contacts ORDER BY id ASC")
        return [dict(row) for row in cur.fetchall()]
