from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routers import expenses, categories, summary

Base.metadata.create_all(bind=engine)

app = FastAPI(title="BudgetSense API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(expenses.router, prefix="/expenses", tags=["expenses"])
app.include_router(categories.router, prefix="/categories", tags=["categories"])
app.include_router(summary.router, prefix="/summary", tags=["summary"])

@app.get("/")
def root():
    return {"message": "BudgetSense API is running"}
