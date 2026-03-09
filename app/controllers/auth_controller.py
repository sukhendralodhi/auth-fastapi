from fastapi import HTTPException
from app.services.auth_service import create_user
from app.utils.hash import hash_password, verify_password
from app.config.database import get_db_connection
from app.utils.jwt_handler import create_token

def register_user(data):
    password = hash_password(data.password)
    create_user(data.name, data.email, password)
    return {
        "message": "User created successfully"
    }

def login_user(data):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    query = """SELECT * FROM users WHERE email=%s"""

    # params must be a tuple/list/dict for mysql-connector
    cursor.execute(query, (data.email,))
    user = cursor.fetchone()

    if not user:
        raise HTTPException(status_code=404,detail="User not found")

    if not verify_password(data.password,user["password"]):
        raise HTTPException(status_code=401,detail="Invalid password")

    token = create_token({"user_id":user["id"]})

    return {"access_token":token}