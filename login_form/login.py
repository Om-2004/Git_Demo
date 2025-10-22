# login_form.py

def login(username, password):
    if username == "admin" and password == "password123":
        print("Login successful!")
    else:
        print("Login failed!")

# Sample usage
login("admin", "password123")
