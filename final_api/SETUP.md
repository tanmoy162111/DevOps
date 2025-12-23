# DevOps Final Project - FastAPI + PostgreSQL

## Setup Instructions

### 1. PostgreSQL Setup (Windows/Kali)

**For Windows:**
- Download and install PostgreSQL from https://www.postgresql.org/download/windows/
- During installation, remember your postgres password
- Add PostgreSQL bin to PATH or use full path

**For Kali Linux:**
```bash
sudo apt update
sudo apt install -y postgresql postgresql-contrib
sudo systemctl enable --now postgresql
sudo systemctl status postgresql --no-pager
```

### 2. Database Configuration

Open PostgreSQL command line:
```bash
# Windows: Open SQL Shell (psql) or
psql -U postgres

# Kali:
sudo -u postgres psql
```

Run these commands:
```sql
CREATE DATABASE apidb;
CREATE USER apiuser WITH PASSWORD 'apipass';
GRANT ALL PRIVILEGES ON DATABASE apidb TO apiuser;
\c apidb

CREATE TABLE IF NOT EXISTS notes (
    id SERIAL PRIMARY KEY,
    text TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS todos (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    is_done BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE TABLE IF NOT EXISTS contacts (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL
);

GRANT ALL ON TABLE notes, todos, contacts TO apiuser;
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO apiuser;
\q
```

### 3. Python Environment Setup

```bash
cd final_api

# Create virtual environment
python -m venv venv

# Activate (Windows Git Bash)
source venv/Scripts/activate

# Activate (Kali/Linux)
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Run the API

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Access Swagger docs at: http://127.0.0.1:8000/docs

### 5. Testing with curl

**Notes API:**
```bash
# Create note
curl -X POST "http://127.0.0.1:8000/notes" -H "Content-Type: application/json" -d "{\"text\":\"hello\"}"

# List notes
curl "http://127.0.0.1:8000/notes"
```

**Todos API:**
```bash
# Create todo
curl -X POST "http://127.0.0.1:8000/todos" -H "Content-Type: application/json" -d "{\"title\":\"buy milk\"}"

# List todos
curl "http://127.0.0.1:8000/todos"
```

**Contacts API:**
```bash
# Create contact
curl -X POST "http://127.0.0.1:8000/contacts" -H "Content-Type: application/json" -d "{\"name\":\"Friend\",\"email\":\"friend@example.com\"}"

# List contacts
curl "http://127.0.0.1:8000/contacts"
```

## Project Structure

```
final_api/
├── .env                 # Database configuration
├── main.py              # FastAPI application with all 3 APIs
├── requirements.txt     # Python dependencies
└── venv/               # Virtual environment (created during setup)
```

## Deliverables Checklist

- [ ] PostgreSQL running (`systemctl status postgresql` or services.msc)
- [ ] Tables created (verify with `\dt` in psql)
- [ ] FastAPI running (uvicorn terminal output)
- [ ] POST endpoints working (test via Swagger or curl)
- [ ] GET endpoints working (test via Swagger or curl)
- [ ] Data persists after restart

## Troubleshooting

**Port busy:**
```bash
# Windows
netstat -ano | findstr :8000

# Kali/Linux
sudo lsof -i :8000
# Kill process with: kill -9 <PID>
```

**Database connection error:**
- Verify PostgreSQL is running
- Check .env file credentials match database setup
- Ensure database and tables exist

**Missing packages:**
```bash
source venv/Scripts/activate  # or venv/bin/activate on Linux
pip install -r requirements.txt
```
