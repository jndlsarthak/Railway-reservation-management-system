from config import DB_CONFIG
import mysql.connector

def Create_Database_Railway():
    """Create the railway database if it doesn't exist"""
    try:
        # Connect without database specified
        conn = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        cursor = conn.cursor()
        
        # Check if database exists
        cursor.execute("SHOW DATABASES LIKE 'railway'")
        if cursor.fetchone():
            print("Database 'railway' already exists")
        else:
            cursor.execute("CREATE DATABASE railway")
            print("Database 'railway' created successfully")
        
        cursor.close()
        conn.close()
        return True
    except mysql.connector.Error as e:
        print(f"Error creating database: {e}")
        return False

if __name__ == "__main__":
    Create_Database_Railway()
