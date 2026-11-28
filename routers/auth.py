from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

# Demo user database
users = {
    "admin": {
        "username": "admin",
        "password": "admin123"
    }
}

# Demo login endpoint
@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):

    user = users.get(form_data.username)

    if not user or user["password"] != form_data.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )

    return {
        "access_token": user["username"],
        "token_type": "bearer"
    }


# Protected endpoint
@router.get("/profile")
def get_profile(token: str = Depends(oauth2_scheme)):

    user = users.get(token)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication token"
        )

    return {
        "message": "Authentication successful",
        "username": user["username"]
    }


# Authentication status
@router.get("/status")
def auth_status():
    return {
        "message": "Authentication router is running"
    }
