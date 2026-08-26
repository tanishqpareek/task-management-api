# Manual Test Suite — Task Management API

**Project:** [Task Management API](https://github.com/tanishqpareek/task-management-api)
**Tested by:** Tanishq Pareek
**Tool used:** Postman
**Environment:** Local (`http://127.0.0.1:8000`), FastAPI + Uvicorn

## 1. Objective

To manually validate the core CRUD functionality of the Task Management API, covering positive scenarios, negative/invalid-input scenarios, and edge cases (repeated operations on a deleted resource).

## 2. Scope

**In scope:**
- `POST /tasks` — task creation, including input validation
- `GET /tasks` — listing all tasks
- `GET /tasks/{id}` — fetching a single task, including non-existent IDs
- `PATCH /tasks/{id}` — partial task updates
- `DELETE /tasks/{id}` — task deletion, including repeated deletion

**Out of scope:**
- Load/performance testing
- Automated test scripts (this round was manual, via Postman)
- Persistent storage behavior (the API uses in-memory storage, so data resets on server restart)

## 3. Test Environment Setup

1. Clone the repo and install dependencies: `pip install -r requirements.txt`
2. Start the server: `uvicorn main:app --reload`
3. Confirm it's live via the interactive docs at `http://127.0.0.1:8000/docs`
4. Send requests using Postman against `http://127.0.0.1:8000`

## 4. Test Cases and Results

| ID | Test Case | Endpoint | Input | Expected Result | Actual Result | Status |
|----|-----------|----------|-------|------------------|----------------|--------|
| TC01 | Create a task with valid data | `POST /tasks` | Valid title, description, priority, status | `201 Created`, task object returned with auto-generated `id`, `created_at`, `updated_at` | `201 Created` — matched | ✅ Pass |
| TC02 | Create a task with a missing required field (title) | `POST /tasks` | `{"description": "...", "priority": "low"}` (no title) | `422 Unprocessable Entity`, "Field required" for `title` | `422 Unprocessable Entity` — matched | ✅ Pass |
| TC03 | Create a task with an invalid enum value | `POST /tasks` | `{"title": "...", "priority": "urgent"}` (invalid priority) | `422 Unprocessable Entity`, rejects value not in `low/medium/high` | `422 Unprocessable Entity` — matched | ✅ Pass |
| TC04 | Retrieve all tasks | `GET /tasks` | — | `200 OK`, returns list containing created task(s) | `200 OK`, list returned correctly | ✅ Pass |
| TC05 | Retrieve a task that does not exist | `GET /tasks/9999` | — | `404 Not Found`, clear error message | `404 Not Found` — "Task with id 9999 not found." | ✅ Pass |
| TC06 | Partially update a task's status | `PATCH /tasks/{id}` | `{"status": "completed"}` | `200 OK`, only `status` (and `updated_at`) changes, other fields untouched | `200 OK`, status updated correctly | ✅ Pass |
| TC07 | Delete an existing task | `DELETE /tasks/{id}` | — | `200 OK`, confirmation message | `200 OK` — "Task 1 deleted successfully." | ✅ Pass |
| TC08 | Delete the same task a second time | `DELETE /tasks/{id}` (same id, already deleted) | — | `404 Not Found` — should not silently succeed or crash | `404 Not Found` — "Task with id 1 not found." | ✅ Pass |

## 5. Summary

- **Total test cases:** 8
- **Passed:** 8
- **Failed:** 0
- **Defects found:** 0

All core CRUD operations behaved as expected. Input validation correctly rejected missing and invalid fields with appropriate `422` responses. Error handling for non-existent resources was consistent and informative (`404` with a descriptive message) across both `GET` and repeated `DELETE` operations. No defects were identified during this round of testing.

## 6. Notes / Possible Future Test Coverage

- Boundary testing on field lengths (e.g. very long `title`/`description` values)
- Testing the `status`/`priority` filter query parameters on `GET /tasks`
- Testing with malformed JSON payloads (not just missing/invalid fields)
- Concurrency behavior if multiple requests modify the same task simultaneously
