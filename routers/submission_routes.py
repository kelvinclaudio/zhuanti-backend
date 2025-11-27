# routers/submission_routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from models import Submission, Problem, User
from schemas import SubmissionCreate, SubmissionOut
from deps import get_db, get_current_user

# 👈 THIS must exist at top level
router = APIRouter(prefix="/submissions", tags=["submissions"])


@router.post("/", response_model=SubmissionOut)
def submit_code(
    submission_in: SubmissionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    # Ensure the problem exists
    problem = db.query(Problem).filter(Problem.id == submission_in.problem_id).first()
    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")

    # TODO: later integrate with MCP check_solution()
    is_correct = False
    score = 0
    feedback = "Automatic evaluation not implemented yet."

    submission = Submission(
        user_id=current_user.id,
        problem_id=problem.id,
        code=submission_in.code,
        is_correct=is_correct,
        score=score,
        feedback=feedback,
    )

    db.add(submission)
    db.commit()
    db.refresh(submission)
    return submission
