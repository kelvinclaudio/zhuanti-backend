# main.py
from fastapi import FastAPI

from db import Base, engine
from routers import auth_routes, problem_routes, submission_routes

# In production maybe use Alembic instead
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Coding Learning Platform Backend")


@app.get("/")
def root():
    return {"message": "Backend is running"}


app.include_router(auth_routes.router)
app.include_router(problem_routes.router)
app.include_router(submission_routes.router)
