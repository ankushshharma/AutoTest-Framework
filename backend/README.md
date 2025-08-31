cd backend
python -m venv venv
source venv/Scripts/activate        # Linux/MacOS
venv\Scripts\activate.bat       # Windows

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload 
# OR
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload


APP available at : http://localhost:8000/

APP Docs available at : http://localhost:8000/docs


# Existing endpoint
@router.get("/me")  # Get current user profile (requires token)

# New signup endpoint  
@router.post("/signup")  # Create new user account