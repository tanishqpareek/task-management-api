# Task Management API

A RESTful API built with **FastAPI** for managing tasks with priority levels, status tracking, and filtering support.

## Features

- Full CRUD — Create, Read, Update, Delete tasks
- Filter tasks by status or priority
- Partial updates (PATCH) — update only the fields you need
- Auto-generated interactive docs via Swagger UI
- Input validation via Pydantic
- Clean JSON responses with proper HTTP status codes

## Tech Stack

| Layer | Technology |
|---|---|
| Framework | FastAPI |
| Validation | Pydantic v2 |
| Server | Uvicorn |
| Storage | In-memory (dict-based) |

---

## Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/tanishqpareek/task-management-api.git
cd task-management-api
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the server

```bash
uvicorn main:app --reload
```

Server starts at: `http://127.0.0.1:8000`

Interactive API docs: `http://127.0.0.1:8000/docs`

---

## API Endpoints

### Base URL: `http://127.0.0.1:8000`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Health check |
| POST | `/tasks` | Create a new task |
| GET | `/tasks` | Get all tasks (with optional filters) |
| GET | `/tasks/{id}` | Get a specific task |
| PATCH | `/tasks/{id}` | Update a task (partial) |
| DELETE | `/tasks/{id}` | Delete a task |

---

## Request & Response Examples

### Create a Task

**POST** `/tasks`

```json
{
  "title": "Build REST API",
  "description": "Create a FastAPI-based task management API",
  "priority": "high",
  "status": "in_progress"
}
```

**Response** `201 Created`

```json
{
  "id": 1,
  "title": "Build REST API",
  "description": "Create a FastAPI-based task management API",
  "priority": "high",
  "status": "in_progress",
  "created_at": "2026-05-23T10:00:00Z",
  "updated_at": "2026-05-23T10:00:00Z"
}
```

---

### Get All Tasks (with filter)

**GET** `/tasks?status=pending&priority=high`

---

### Update a Task (partial)

**PATCH** `/tasks/1`

```json
{
  "status": "completed"
}
```

---

### Delete a Task

**DELETE** `/tasks/1`

**Response** `200 OK`

```json
{
  "message": "Task 1 deleted successfully."
}
```

---

## Data Models

### Task Fields

| Field | Type | Required | Values |
|---|---|---|---|
| `title` | string | Yes | 1–200 characters |
| `description` | string | No | up to 1000 characters |
| `priority` | enum | No | `low`, `medium`, `high` |
| `status` | enum | No | `pending`, `in_progress`, `completed` |

---

## Project Structure

```
task-management-api/
├── main.py          # FastAPI app, route definitions
├── models.py        # Pydantic request/response models
├── database.py      # In-memory data store and CRUD logic
├── requirements.txt
└── README.md
```

---

## Author

**Tanishq Pareek**  
[GitHub](https://github.com/tanishqpareek) · [LinkedIn](https://linkedin.com/in/tanishqpareek) · tanishqpareek@gmail.com
