from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import getdb
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse, token
from app.utils.hashing import hash_password, verify_password
from fastapi.security import OAuth2PasswordRequestForm
from app.utils.token import create_token
from app.utils.dependencies import current_user


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register",response_model=UserResponse)
def register_user(
    request: UserCreate,
    db: Session = Depends(getdb)
):

    existing_user = db.query(User).filter(
        User.email == request.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    new_user = User(
        name=request.name,
        email=request.email,
        password=hash_password(request.password),
        role=request.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@router.post("/login", response_model= token)
def login(request: OAuth2PasswordRequestForm = Depends(),
          db:Session = Depends(getdb)):

    user = db.query(User).filter(User.email == request.username).first()

    if user is None:
        raise HTTPException(
            status_code= 401,
            detail = "Invalid username or password"
        )

    if not verify_password(request.password,user.password):
        raise HTTPException(
            status_code= 401,
            detail = "Invalid username or password"
        )

    access_token = create_token({"sub": str(user.id)})

    return {
        "access_token" : access_token,
        "token_type" : "bearer"
    }



@router.get("/me", response_model= UserResponse)
def get_current_user(current_user: User = Depends(current_user)):
    return current_user