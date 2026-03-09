from app.config.database import get_db_connection

def create_user(name, email, password):
    conn = get_db_connection()
    cursor = conn.cursor()

    query = """INSERT INTO users (name, email, password) 
    VALUES (%s, %s, %s)
    """

    cursor.execute(query, (name, email, password))
    conn.commit()

    cursor.close()
    conn.close()