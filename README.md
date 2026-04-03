# BudgetSense API

A RESTful expense tracking API built with **Python + FastAPI + SQLAlchemy**.

## Tech Stack
- Python 3.11+
- FastAPI
- SQLAlchemy (ORM)
- SQLite (dev) — swap with PostgreSQL for prod
- Pydantic v2

## Setup

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

API docs auto-generated at: http://localhost:8000/docs

## Endpoints

### Expenses
| Method | Route | Description |
|--------|-------|-------------|
| GET | /expenses/ | List all expenses (filter by category, month, year) |
| POST | /expenses/ | Create a new expense |
| GET | /expenses/{id} | Get single expense |
| PUT | /expenses/{id} | Update expense |
| DELETE | /expenses/{id} | Delete expense |

### Categories
| Method | Route | Description |
|--------|-------|-------------|
| GET | /categories/ | List all categories |
| POST | /categories/ | Create a category |
| DELETE | /categories/{id} | Delete a category |

### Summary
| Method | Route | Description |
|--------|-------|-------------|
| GET | /summary/totals | Total spend all-time + this month |
| GET | /summary/monthly?year=2024 | Spending per month |
| GET | /summary/by-category | Spending grouped by category |
