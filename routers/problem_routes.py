# routers/problem_routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from models import Problem
from schemas import ProblemOut
from deps import get_db

router = APIRouter(prefix="/problems", tags=["problems"])


@router.get("/", response_model=list[ProblemOut])
def list_problems(db: Session = Depends(get_db)):
    problems = db.query(Problem).all()
    return problems


@router.get("/{problem_id}", response_model=ProblemOut)
def get_problem(problem_id: int, db: Session = Depends(get_db)):
    problem = db.query(Problem).filter(Problem.id == problem_id).first()
    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")
    return problem
