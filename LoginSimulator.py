# Simple Login Simulator

# Stored user credentials (like a mini database)
stored_username = "admin"
stored_password = "1234"

# Number of attempts allowed
max_attempts = 3
attempts = 0

print("=== LOGIN SYSTEM ===")

while attempts < max_attempts:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == stored_username and password == stored_password:
        print("Login successful! Welcome,", username)
        break
    else:
        attempts += 1
        print("Invalid credentials. Attempts left:", max_attempts - attempts)

# If user fails all attempts
if attempts == max_attempts:
    print("Account locked. Too many failed attempts.")