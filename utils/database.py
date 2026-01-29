import mysql.connector
from config import get_db_connection

def execute_query(query, params=None, fetch=False):
    """Execute a database query with proper error handling"""
    conn = get_db_connection()
    if not conn:
        return None
    
    try:
        cursor = conn.cursor()
        cursor.execute(query, params or ())
        
        if fetch:
            result = cursor.fetchall()
            cursor.close()
            conn.close()
            return result
        else:
            conn.commit()
            cursor.close()
            conn.close()
            return True
    except mysql.connector.Error as e:
        print(f"Database error: {e}")
        conn.rollback()
        cursor.close()
        conn.close()
        return None

