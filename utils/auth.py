from utils.database import execute_query
import hashlib

def hash_password(password):
    """Hash password using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

def login(username, password):
    """Authenticate user and return user data if successful"""
    hashed_password = hash_password(password)
    query = "SELECT user_name, fname, lname, phno, gender FROM user_accounts WHERE user_name = %s AND password = %s"
    result = execute_query(query, (username, hashed_password), fetch=True)
    
    if result and len(result) > 0:
        return {
            'username': result[0][0],
            'fname': result[0][1],
            'lname': result[0][2],
            'phno': result[0][3],
            'gender': result[0][4]
        }
    return None

def signup(fname, lname, username, password, phno, gender):
    """Register a new user"""
    # Check if username already exists
    check_query = "SELECT user_name FROM user_accounts WHERE user_name = %s"
    existing = execute_query(check_query, (username,), fetch=True)
    
    if existing:
        return False, "Username already exists"
    
    # Check if phone number already exists
    check_query = "SELECT phno FROM user_accounts WHERE phno = %s"
    existing = execute_query(check_query, (phno,), fetch=True)
    
    if existing:
        return False, "Phone number already registered"
    
    # Insert new user
    hashed_password = hash_password(password)
    insert_query = "INSERT INTO user_accounts (fname, lname, user_name, password, phno, gender) VALUES (%s, %s, %s, %s, %s, %s)"
    result = execute_query(insert_query, (fname, lname, username, hashed_password, phno, gender))
    
    if result:
        return True, "Sign up successful"
    return False, "Failed to create account"

def delete_account(username, password):
    """Delete user account after verifying password"""
    hashed_password = hash_password(password)
    query = "DELETE FROM user_accounts WHERE user_name = %s AND password = %s"
    result = execute_query(query, (username, hashed_password))
    
    if result:
        return True, "Account deleted successfully"
    return False, "Invalid username or password"

def get_account_details(username):
    """Get account details for a user"""
    query = "SELECT fname, lname, user_name, phno, gender, created_at FROM user_accounts WHERE user_name = %s"
    result = execute_query(query, (username,), fetch=True)
    
    if result and len(result) > 0:
        return {
            'fname': result[0][0],
            'lname': result[0][1],
            'username': result[0][2],
            'phno': result[0][3],
            'gender': result[0][4],
            'created_at': result[0][5]
        }
    return None

# Legacy function names for backward compatibility with terminal version
def checking():
    """Terminal version login"""
    username = input("Enter username: ")
    password = input("Enter password: ")
    
    user = login(username, password)
    if user:
        print("Login successful.\n")
        return username
    else:
        print("Login failed.\n")
        return None

def checking_1():
    """Terminal version signup"""
    fname = input("Enter your first name: ")
    lname = input("Enter your last name: ")
    username = input("Enter username: ")
    password = input("Set a password: ")
    phno = input("Enter your phone number: ")
    gender = input("Enter your gender (M/F/N): ").upper()
    
    success, message = signup(fname, lname, username, password, phno, gender)
    print(message)
    return success

def checking_2():
    """Terminal version delete account"""
    username = input("Enter username: ")
    password = input("Enter password: ")
    
    success, message = delete_account(username, password)
    print(message)
    if success:
        return True
    return False

def checking_3(username):
    """Terminal version account details"""
    details = get_account_details(username)
    if details:
        print("\n--- Account Details ---")
        print(f"Name: {details['fname']} {details['lname']}")
        print(f"Username: {details['username']}")
        print(f"Phone: {details['phno']}")
        print(f"Gender: {details['gender']}")
        print(f"Account created: {details['created_at']}")
    else:
        print("User details not found.")
