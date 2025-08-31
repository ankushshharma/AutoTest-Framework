from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from app.database import get_db_session
from app.models.user import User  # SQLAlchemy model
import app.crud.user_crud as user_crud  # CRUD functions

router = APIRouter()

@router.get("/", response_model=List[dict])
async def list_users(limit: int = 100, db: AsyncSession = Depends(get_db_session)):
    users = await user_crud.list_users(db, limit=limit)
    # Convert ORM objects to dictionaries (or use Pydantic schemas)
    return [user.__dict__ for user in users]

@router.get("/{user_id}", response_model=dict)
async def get_user(user_id: int, db: AsyncSession = Depends(get_db_session)):
    user = await user_crud.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user.__dict__

@router.post("/", response_model=dict)
async def create_user(firebase_uid: str, email: str, display_name: Optional[str] = None, db: AsyncSession = Depends(get_db_session)):
    # check if user already exists
    existing_user = await user_crud.get_user_by_firebase_uid(db, firebase_uid)
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")
    user = await user_crud.create_user(db, firebase_uid=firebase_uid, email=email, display_name=display_name)
    return user.__dict__
