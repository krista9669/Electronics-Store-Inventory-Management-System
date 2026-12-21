from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session

from .. import repositories
from ..change_log import record_change
from ..config import (
    ACCESS_TOKEN_MINUTES,
    COOKIE_SECURE,
)
from ..db import get_db
from ..models import User
from ..schemas import LoginRequest, LoginResponse, UserCreate, UserResponse
from ..security import (
    LOGIN_LOCKOUT_HOURS,
    LOGIN_MAX_FAILED_ATTEMPTS,
    create_access_token,
    get_current_user,
    hash_password,
    require_super_admin,
    verify_password,
)

router = APIRouter()


@router.post("/api/auth/login", response_model=LoginResponse)
def login(
    payload: LoginRequest,
    response: Response,
    db: Session = Depends(get_db),
):
    user = repositories.find_user_by_username(db, payload.username.strip())
    now = datetime.now(timezone.utc)
    lockout_detail = (
        "Account locked after too many failed login attempts. "
        f"The {LOGIN_LOCKOUT_HOURS}-hour lockout period must expire "
        "before another login."
    )

    if user and user.active and user.locked_until is not None:
        locked_until = user.locked_until
        if locked_until.tzinfo is None:
            locked_until = locked_until.replace(tzinfo=timezone.utc)
        if now < locked_until:
            repositories.create_user_action_log(
                db,
                user=None,
                action="LOGIN_FAILED",
                resource="/api/auth/login",
                details="Invalid credentials",
            )
            raise HTTPException(status_code=401, detail=lockout_detail)
        user.failed_login_attempts = 0
        user.locked_until = None

    if (
        not user
        or not user.active
        or not verify_password(payload.password, user.password_hash)
    ):
        if user and user.active:
            user.failed_login_attempts += 1
            if user.failed_login_attempts >= LOGIN_MAX_FAILED_ATTEMPTS:
                user.locked_until = now + timedelta(hours=LOGIN_LOCKOUT_HOURS)

        repositories.create_user_action_log(
            db,
            user=None,
            action="LOGIN_FAILED",
            resource="/api/auth/login",
            details="Invalid credentials",
        )
        locked_until = user.locked_until if user else None
        if locked_until is not None and locked_until.tzinfo is None:
            locked_until = locked_until.replace(tzinfo=timezone.utc)
        if (
            user
            and user.active
            and locked_until is not None
            and now < locked_until
        ):
            raise HTTPException(status_code=401, detail=lockout_detail)
        raise HTTPException(status_code=401, detail="Invalid credentials")

    user.failed_login_attempts = 0
    user.locked_until = None
    user.last_activity = now
    db.commit()
    repositories.create_user_action_log(
        db,
        user=user,
        action="LOGIN_SUCCESS",
        resource="/api/auth/login",
    )

    access_token = create_access_token(user)
    response.set_cookie(
        key="eims_session",
        value=access_token,
        httponly=True,
        secure=COOKIE_SECURE,
        samesite="strict",
        max_age=ACCESS_TOKEN_MINUTES * 60,
    )
    return LoginResponse(access_token=access_token, role=user.role)


@router.post("/api/auth/logout")
def logout(
    response: Response,
    user: User = Depends(get_current_user),
):
    response.delete_cookie(
        key="eims_session",
        httponly=True,
        secure=COOKIE_SECURE,
        samesite="strict",
    )
    return {"message": "Logged out successfully"}


@router.get("/api/me")
def me(user: User = Depends(get_current_user)):
    return {"id": user.id, "username": user.username, "role": user.role}


@router.post("/api/users", response_model=UserResponse, status_code=201)
def create_user(
    payload: UserCreate,
    db: Session = Depends(get_db),
    user: User = Depends(require_super_admin),
):
    username = payload.username.strip()
    if repositories.find_user_by_username(db, username):
        raise HTTPException(status_code=409, detail="Username already exists")

    account = User(
        username=username,
        password_hash=hash_password(payload.password),
        role=payload.role,
    )
    db.add(account)
    db.commit()
    db.refresh(account)
    repositories.create_user_action_log(
        db,
        user=user,
        action="CREATE_USER",
        resource=f"/api/users/{account.id}",
        details=f"Created {account.role} account {account.username}",
    )
    record_change(
        db,
        actor=user,
        action="USER_CREATED",
        entity_type="user",
        entity_id=account.id,
        changes={"username": account.username, "role": account.role},
    )
    return account


@router.get("/api/users", response_model=list[UserResponse])
def list_users(
    db: Session = Depends(get_db),
    user: User = Depends(require_super_admin),
):
    return repositories.list_users(db)
