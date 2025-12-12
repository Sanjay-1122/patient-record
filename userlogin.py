import mysql.connector
import hashlib

# ---------------- MYSQL CONNECTION ----------------
def get_connection():

    return mysql.connector.connect(
        host="localhost",
        user="root",          # your MySQL username
        password="",          # your MySQL password
        database="user_system"
    )

# ------------ PASSWORD HASH FUNCTION --------------
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# ---------------- REGISTER USER -------------------
def register_user():
    username = input("Enter new username: ")
    password = input("Enter new password: ")

    conn = get_connection()
    cursor = conn.cursor()

    # Check if username exists
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()

    if result:
        print("❌ Username already exists!")
    else:
        hashed = hash_password(password)
        cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, hashed))
        conn.commit()
        print("✅ Registration successful!")

    cursor.close()
    conn.close()


# ---------------- LOGIN VALIDATION ----------------
def login_user():
    username = input("Enter username: ")
    password = input("Enter password: ")

    conn = get_connection()
    cursor = conn.cursor()

    hashed = hash_password(password)

    cursor.execute("SELECT * FROM users WHERE username = %s AND password = %s",
                   (username, hashed))
    result = cursor.fetchone()

    if result:
        print("✅ Login successful! Welcome", username)
    else:
        print("❌ Invalid username or password")

    cursor.close()
    conn.close()


# ---------------------- MENU -----------------------
def main():
    while True:
        print("\n---- USER LOGIN / REGISTRATION SYSTEM ----")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register_user()
        elif choice == "2":
            login_user()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")

main()
