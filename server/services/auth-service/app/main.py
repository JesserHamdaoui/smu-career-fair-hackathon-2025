from fastapi import FastAPI, HTTPException, status, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timedelta
from typing import Optional
from database import Database
from models import (
    UserCreate, UserLogin, User, Token, UserInDB,
    RefreshTokenRequest, ForgotPasswordRequest, ResetPasswordRequest,
    VerifyEmailRequest
)
from auth import (
    verify_password, get_password_hash, create_access_token,
    create_refresh_token, verify_token, generate_reset_token,
    generate_verification_token
)

app = FastAPI(title="Auth Service")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],  # Frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_db():
    await Database.connect_db()
    # Create indexes
    users_collection = Database.get_collection("users")
    await users_collection.create_index("email", unique=True)

@app.on_event("shutdown")
async def shutdown_db():
    await Database.close_db()

@app.get("/health")
def health():
    return {"status": "auth-service ok"}

async def get_user_by_email(email: str) -> Optional[UserInDB]:
    """Get user from database by email"""
    users_collection = Database.get_collection("users")
    user_dict = await users_collection.find_one({"email": email})
    if user_dict:
        return UserInDB(**user_dict)
    return None

async def create_user_in_db(user: UserCreate) -> UserInDB:
    """Create new user in database"""
    users_collection = Database.get_collection("users")
    
    # Check if user already exists
    existing_user = await get_user_by_email(user.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Hash password and create user
    hashed_password = get_password_hash(user.password)
    verification_token = generate_verification_token()
    
    user_dict = {
        "email": user.email,
        "full_name": user.full_name,
        "hashed_password": hashed_password,
        "is_active": True,
        "is_verified": False,
        "verification_token": verification_token,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }
    
    result = await users_collection.insert_one(user_dict)
    user_dict["_id"] = result.inserted_id
    
    # TODO: Send verification email with token
    
    return UserInDB(**user_dict)

async def authenticate_user(email: str, password: str) -> Optional[UserInDB]:
    """Authenticate user with email and password"""
    user = await get_user_by_email(email)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user

async def get_current_user(authorization: Optional[str] = Header(None)) -> User:
    """Get current user from JWT token"""
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    token = authorization.replace("Bearer ", "")
    email = verify_token(token, "access")
    
    if email is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user = await get_user_by_email(email)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )
    
    return User(
        id=str(user.id),
        email=user.email,
        full_name=user.full_name,
        is_active=user.is_active,
        is_verified=user.is_verified,
        created_at=user.created_at,
        updated_at=user.updated_at
    )

@app.post("/register", response_model=dict, status_code=status.HTTP_201_CREATED)
async def register(user: UserCreate):
    """Register a new user"""
    try:
        db_user = await create_user_in_db(user)
        return {
            "message": "User registered successfully. Please check your email to verify your account.",
            "user": {
                "id": str(db_user.id),
                "email": db_user.email,
                "full_name": db_user.full_name
            }
        }
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Registration failed: {str(e)}"
        )

@app.post("/login", response_model=Token)
async def login(user_credentials: UserLogin):
    """Login user and return JWT tokens"""
    user = await authenticate_user(user_credentials.email, user_credentials.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is inactive"
        )
    
    # Create tokens
    access_token = create_access_token(data={"sub": user.email})
    refresh_token = create_refresh_token(data={"sub": user.email})
    
    return Token(
        access_token=access_token,
        refresh_token=refresh_token
    )

@app.post("/refresh", response_model=Token)
async def refresh_token(request: RefreshTokenRequest):
    """Refresh access token using refresh token"""
    email = verify_token(request.refresh_token, "refresh")
    
    if email is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired refresh token"
        )
    
    user = await get_user_by_email(email)
    if not user or not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found or inactive"
        )
    
    # Create new tokens
    access_token = create_access_token(data={"sub": user.email})
    new_refresh_token = create_refresh_token(data={"sub": user.email})
    
    return Token(
        access_token=access_token,
        refresh_token=new_refresh_token
    )

@app.get("/me", response_model=User)
async def get_me(current_user: User = Depends(get_current_user)):
    """Get current user information"""
    return current_user

@app.post("/verify-email", response_model=dict)
async def verify_email(request: VerifyEmailRequest):
    """Verify user email with token"""
    users_collection = Database.get_collection("users")
    
    user_dict = await users_collection.find_one({"verification_token": request.token})
    if not user_dict:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid verification token"
        )
    
    # Update user as verified
    await users_collection.update_one(
        {"_id": user_dict["_id"]},
        {
            "$set": {
                "is_verified": True,
                "verification_token": None,
                "updated_at": datetime.utcnow()
            }
        }
    )
    
    return {"message": "Email verified successfully"}

@app.post("/forgot-password", response_model=dict)
async def forgot_password(request: ForgotPasswordRequest):
    """Request password reset"""
    user = await get_user_by_email(request.email)
    
    # Always return success even if user doesn't exist (security best practice)
    if not user:
        return {"message": "If the email exists, a password reset link has been sent"}
    
    # Generate reset token
    reset_token = generate_reset_token()
    reset_token_expires = datetime.utcnow() + timedelta(hours=1)
    
    users_collection = Database.get_collection("users")
    await users_collection.update_one(
        {"email": request.email},
        {
            "$set": {
                "reset_token": reset_token,
                "reset_token_expires": reset_token_expires,
                "updated_at": datetime.utcnow()
            }
        }
    )
    
    # TODO: Send reset email with token
    
    return {"message": "If the email exists, a password reset link has been sent"}

@app.post("/reset-password", response_model=dict)
async def reset_password(request: ResetPasswordRequest):
    """Reset password with token"""
    users_collection = Database.get_collection("users")
    
    user_dict = await users_collection.find_one({
        "reset_token": request.token,
        "reset_token_expires": {"$gt": datetime.utcnow()}
    })
    
    if not user_dict:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid or expired reset token"
        )
    
    # Update password
    hashed_password = get_password_hash(request.new_password)
    await users_collection.update_one(
        {"_id": user_dict["_id"]},
        {
            "$set": {
                "hashed_password": hashed_password,
                "reset_token": None,
                "reset_token_expires": None,
                "updated_at": datetime.utcnow()
            }
        }
    )
    
    return {"message": "Password reset successfully"}

@app.post("/logout", response_model=dict)
async def logout(current_user: User = Depends(get_current_user)):
    """Logout user (client should discard tokens)"""
    # In a stateless JWT setup, logout is handled client-side
    # For more security, you could implement a token blacklist
    return {"message": "Logged out successfully"}
