from fastapi import APIRouter, Depends
from app.services.auth_service import verify_firebase_token
from pydantic import BaseModel, EmailStr
from firebase_admin import auth as firebase_auth
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db_session
import app.crud.user_crud as user_crud
from fastapi import HTTPException
from app.services.firebase_service import *  # This ensures Firebase is initialized
import requests
from app.config import settings

router = APIRouter()

print(settings.FIREBASE_API_KEY)
print(settings.FIREBASE_PROJECT_ID)

# Request schema for login
class LoginRequest(BaseModel):
    email: EmailStr
    password: str

# Request schema for signup
class SignupRequest(BaseModel):
    email: EmailStr
    password: str
    display_name: str = None

@router.post("/login")
async def login_user(login_data: LoginRequest):
    """
    Login user with email/password using Firebase REST API
    Returns Firebase ID token for frontend to use
    """
    try:
        # Firebase REST API endpoint for email/password login
        firebase_api_key = settings.FIREBASE_API_KEY  
        if not firebase_api_key:
            raise HTTPException(status_code=500, detail="Firebase API key not configured")
        
        url = f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={firebase_api_key}"
        
        payload = {
            "email": login_data.email,
            "password": login_data.password,
            "returnSecureToken": True
        }
        
        response = requests.post(url, json=payload)
        
        if response.status_code == 200:
            data = response.json()
            return {
                "message": "Login successful",
                "idToken": data["idToken"],
                "refreshToken": data["refreshToken"],
                "expiresIn": data["expiresIn"],
                "localId": data["localId"],
                "email": data["email"],
                "displayName": data.get("displayName", "")
            }
        else:
            error_data = response.json()
            error_message = error_data.get("error", {}).get("message", "Login failed")
            
            # Map Firebase error codes to user-friendly messages
            if error_message == "EMAIL_NOT_FOUND":
                raise HTTPException(status_code=404, detail="No account found with this email")
            elif error_message == "INVALID_PASSWORD":
                raise HTTPException(status_code=401, detail="Invalid password")
            elif error_message == "USER_DISABLED":
                raise HTTPException(status_code=403, detail="User account has been disabled")
            elif error_message == "TOO_MANY_ATTEMPTS_TRY_LATER":
                raise HTTPException(status_code=429, detail="Too many failed attempts. Try again later")
            elif error_message == "INVALID_EMAIL":
                raise HTTPException(status_code=400, detail="Invalid email format")
            else:
                raise HTTPException(status_code=400, detail=f"Login failed: {error_message}")
                
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail="Authentication service unavailable")
    except HTTPException:
        raise  # Re-raise HTTP exceptions
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Login failed: {str(e)}")


@router.get("/me")
async def get_me(user=Depends(verify_firebase_token)):
    return {
        "uid": user["uid"],
        "email": user.get("email"),
        "firebase_provider": user.get("firebase", ""),
    }

# @router.post("/signup")
# async def signup_user(
#     signup_data: SignupRequest,
#     db: AsyncSession = Depends(get_db_session)
# ):
#     try:
#         # Create user in Firebase
#         firebase_user = firebase_auth.create_user(
#             email=signup_data.email,
#             password=signup_data.password,
#             display_name=signup_data.display_name
#         )
        
#         # Create user record in your database
#         db_user = await user_crud.create_user(
#             db,
#             firebase_uid=firebase_user.uid,
#             email=signup_data.email,
#             display_name=signup_data.display_name or "",
#             role='tester'  # Default role
#         )
        
#         return {
#             "message": "User created successfully",
#             "uid": firebase_user.uid,
#             "email": firebase_user.email,
#             "user_id": db_user.id
#         }
        
#     except firebase_auth.EmailAlreadyExistsError:
#         raise HTTPException(
#             status_code=400,
#             detail="Email already exists"
#         )
#     except firebase_auth.InvalidEmailError:
#         raise HTTPException(
#             status_code=400,
#             detail="Invalid email address"
#         )
#     except firebase_auth.WeakPasswordError:
#         raise HTTPException(
#             status_code=400,
#             detail="Password is too weak"
#         )
#     except Exception as e:
#         raise HTTPException(
#             status_code=500,
#             detail=f"Failed to create user: {str(e)}"
#         )

@router.post("/signup")
async def signup_user(signup_data: SignupRequest, db: AsyncSession = Depends(get_db_session)):
    """
    Signup user with email/password using Firebase REST API
    Creates user in Firebase and in backend database
    """
    try:
        firebase_api_key = settings.FIREBASE_API_KEY
        if not firebase_api_key:
            raise HTTPException(status_code=500, detail="Firebase API key not configured")

        # Firebase REST API endpoint for signup
        url = f"https://identitytoolkit.googleapis.com/v1/accounts:signUp?key={firebase_api_key}"
        payload = {
            "email": signup_data.email,
            "password": signup_data.password,
            "returnSecureToken": True
        }

        response = requests.post(url, json=payload)

        if response.status_code == 200:
            data = response.json()
            
            # Create user record in your database
            db_user = await user_crud.create_user(
                db,
                firebase_uid=data["localId"],
                email=signup_data.email,
                display_name=signup_data.display_name or "",
                role='tester'  # Default role
            )
            
            return {
                "message": "User created successfully",
                "uid": data["localId"],
                "email": signup_data.email,
                "user_id": db_user.id,
                "idToken": data["idToken"],
                "refreshToken": data["refreshToken"],
                "expiresIn": data["expiresIn"]
            }
        else:
            error_data = response.json()
            error_message = error_data.get("error", {}).get("message", "Signup failed")

            # Map Firebase error codes to user-friendly messages
            if error_message == "EMAIL_EXISTS":
                raise HTTPException(status_code=400, detail="Email already exists")
            elif error_message == "INVALID_EMAIL":
                raise HTTPException(status_code=400, detail="Invalid email address")
            elif error_message == "WEAK_PASSWORD" or error_message == "TOO_SHORT":
                raise HTTPException(status_code=400, detail="Password is too weak")
            else:
                raise HTTPException(status_code=400, detail=f"Signup failed: {error_message}")

    except requests.exceptions.RequestException:
        raise HTTPException(status_code=500, detail="Authentication service unavailable")
    except HTTPException:
        raise  # Re-raise HTTP exceptions
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Signup failed: {str(e)}")
