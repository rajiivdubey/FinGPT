from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.auth.security import create_access_token
from app.database.db import get_db
from app.models.user import User
from app.auth.schemas import UserLogin, UserCreate, get_password_hash, verify_password

from fastapi import Header, HTTPException, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.auth.security import verify_token

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

security = HTTPBearer()

@router.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    # Check email and phone number
    existing_user = db.query(User).filter(
        or_(
            User.email == user.email,
            User.mobile == user.mobile_number
        )
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email or Mobile already registered"
        )

    db_user = User(
        name=user.name,
        email=user.email,
        mobile=user.mobile_number,
        hashed_password=get_password_hash(user.password)
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return {
        "message": "User Registered Successfully",
        "user_id": db_user.id
    }

@router.post("/login")
def login(
        user: UserLogin,
        db: Session = Depends(get_db)
):

    db_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid Credentials"
        )

    if not verify_password(
            user.password,
            db_user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid Credentials"
        )

    access_token = create_access_token(
        data={
            "user_id": db_user.id,
            "email": db_user.email,
            "name": db_user.name
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }




@router.get("/me")
def get_me(credentials: HTTPAuthorizationCredentials = Security(security)):
    #import pdb;pdb.set_trace()
    #print("AUTH HEADER TOKEN:", credentials.credentials)

    token = credentials.credentials

    payload = verify_token(token)

    if payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid Token"
        )

    return payload