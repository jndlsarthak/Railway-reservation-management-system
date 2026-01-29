from config import get_db_connection
import mysql.connector

def table_creation_railway():
    """Create the railway tickets table"""
    conn = get_db_connection()
    if not conn:
        print("Failed to connect to database")
        return False
    
    try:
        cursor = conn.cursor()
        # Check if table exists
        cursor.execute("SHOW TABLES LIKE 'railway'")
        if cursor.fetchone():
            print("Table 'railway' already exists")
            cursor.close()
            conn.close()
            return True
        
        sl = '''CREATE TABLE railway (
            ticket_id INT AUTO_INCREMENT PRIMARY KEY,
            user_name VARCHAR(100) NOT NULL,
            name VARCHAR(100) NOT NULL,
            phno VARCHAR(15) NOT NULL,
            age INT(4) NOT NULL,
            gender VARCHAR(50),
            from_f VARCHAR(100) NOT NULL,
            to_t VARCHAR(100) NOT NULL,
            date_d DATE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_name) REFERENCES user_accounts(user_name) ON DELETE CASCADE
        )'''
        cursor.execute(sl)
        conn.commit()
        print("Table 'railway' created successfully")
        cursor.close()
        conn.close()
        return True
    except mysql.connector.Error as e:
        print(f"Error creating railway table: {e}")
        conn.rollback()
        cursor.close()
        conn.close()
        return False

def table_creation_user_accounts():
    """Create the user accounts table"""
    conn = get_db_connection()
    if not conn:
        print("Failed to connect to database")
        return False
    
    try:
        cursor = conn.cursor()
        # Check if table exists
        cursor.execute("SHOW TABLES LIKE 'user_accounts'")
        if cursor.fetchone():
            print("Table 'user_accounts' already exists")
            cursor.close()
            conn.close()
            return True
        
        sl = '''CREATE TABLE user_accounts (
            user_name VARCHAR(100) PRIMARY KEY,
            fname VARCHAR(100) NOT NULL,
            lname VARCHAR(100),
            password VARCHAR(255) NOT NULL,
            phno VARCHAR(15) NOT NULL,
            gender VARCHAR(50),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )'''
        cursor.execute(sl)
        conn.commit()
        print("Table 'user_accounts' created successfully")
        cursor.close()
        conn.close()
        return True
    except mysql.connector.Error as e:
        print(f"Error creating user_accounts table: {e}")
        conn.rollback()
        cursor.close()
        conn.close()
        return False

if __name__ == "__main__":
    print("Creating database tables...")
    table_creation_user_accounts()
    table_creation_railway()
    print("Done!")
