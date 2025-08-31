from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.services.auth_service import get_current_user
from app.database import get_db_session
import app.crud.user_crud as user_crud

router = APIRouter()

@router.post("/")
async def create_user(firebase_uid: str, email: str, display_name: str | None = None, db: AsyncSession = Depends(get_db_session)):
    user = await user_crud.create_user(db, firebase_uid=firebase_uid, email=email, display_name=display_name)
    return user

@router.get("/{user_id}")
async def get_user(user_id: int, db: AsyncSession = Depends(get_db_session)):
    user = await user_crud.get_user_by_id(db, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user
