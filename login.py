import sqlite3

# Hardcoded credentials - VULNERABILITY 1
ADMIN_PASSWORD = "admin123"

def login_user(username, password):
    # Unsafe query construction - SQL INJECTION risk - VULNERABILITY 2
    query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
    
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query)  # No input validation - VULNERABILITY 3
    result = cursor.fetchone()
    conn.close()
    
    if result:
        print("Login successful!")
        return True
    else:
        print("Login failed!")
        return False

# No error handling for edge cases - VULNERABILITY 4
def main():
    user = input("Enter username: ")
    # No input validation or sanitization
    pwd = input("Enter password: ")
    login_user(user, pwd)

if __name__ == "__main__":
    main()
