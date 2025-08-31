import firebase_admin
from firebase_admin import credentials, auth
import os

firebase_key_path = os.path.join(os.path.dirname(__file__), "../serviceAccountKey.json")
if not firebase_admin._apps:
    cred = credentials.Certificate(firebase_key_path)
    firebase_admin.initialize_app(cred)
