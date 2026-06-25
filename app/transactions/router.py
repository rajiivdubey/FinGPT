from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.auth.security import get_current_user
from app.database.db import get_db
from app.models.statement_file import StatementFile
from app.parsers.pdf_parser import read_pdf

router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
)


@router.post("/parse/{statement_id}")
def parse_statement(
    statement_id: int,
    current_user= Depends(get_current_user),
    db: Session = Depends(get_db)
):

    statement = db.query(StatementFile).filter(
        StatementFile.id == statement_id,
        StatementFile.user_id == current_user["user_id"]
    ).first()

    if not statement:
        raise HTTPException(
            status_code=404,
            detail="Statement not found"
        )

    transactions = read_pdf(statement.file_path)

    return {
        "statement_id": statement.id,
        "user_id": current_user["user_id"],
        "total_transactions": len(transactions),
        "transactions": transactions
    }