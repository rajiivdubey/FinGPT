from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from datetime import datetime
import os
import hashlib

from app import transactions
from app.auth.security import get_current_user
from app.upload.schemas import UploadResponse

from sqlalchemy.orm import Session
from app.database.db import get_db
from app.models.statement_file import StatementFile

router = APIRouter(
    prefix="/upload",
    tags=["Upload"]
)


@router.post("/statement")
async def upload_statement(file: UploadFile = File(...),current_user=Depends(get_current_user),db: Session = Depends(get_db)):
    user_id = current_user["user_id"]
    email = current_user["email"]

    # Read file content
    file_content = await file.read()

    MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail="File size should be less than 10 MB"
        )

    ALLOWED_EXTENSIONS = [".xlsx", ".xls",".csv",".pdf"]

    file_extension = os.path.splitext(
        file.filename
    )[1].lower()

    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only Excel, CSV, PDF files are allowed"
        )
    # Generate file hash
    file_hash = hashlib.sha256(file_content).hexdigest()

    existing_file = db.query(StatementFile).filter(
        StatementFile.file_hash == file_hash
    ).first()

    if existing_file:
        raise HTTPException(
            status_code=400,
            detail="This file has already been uploaded"
        )
    # Create timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Get safe filename
    original_filename = os.path.basename(file.filename)

    # Create stored filename
    stored_filename = (
        f"user_{user_id}_{timestamp}_{original_filename}"
    )

    # Create user folder
    user_folder = os.path.join(
        "uploaded_files",
        f"user_{user_id}"
    )

    os.makedirs(user_folder,exist_ok=True)

    # Full file path
    file_path = os.path.join(user_folder,stored_filename)

    # Save file
    with open(file_path, "wb") as buffer:
        buffer.write(file_content)

    statement_file = StatementFile(
        user_id=user_id,
        original_filename=original_filename,
        stored_filename=stored_filename,
        file_path=file_path,
        file_hash=file_hash,
        file_size=len(file_content)
    )


    db.add(statement_file)
    db.commit()
    db.refresh(statement_file)

    return UploadResponse(
        message="File uploaded successfully",
        file_id=statement_file.id,
        user_id=user_id,
        email=email,
        original_filename=original_filename,
        stored_filename=stored_filename,
        file_hash=file_hash,
        file_path=file_path
    )
