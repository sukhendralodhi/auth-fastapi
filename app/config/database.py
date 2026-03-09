import mysql.connector

def get_db_connection():
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Sukhendra@2026#',
        database='fastapi_blog'
    )
    return connection