# ===== TASK 1: Password Validator =====
# Create a custom WeakPasswordError exception
# The function should validate password strength and raise WeakPasswordError if:
# - Password is less than 8 characters
# - Password doesn't contain at least one digit
# If input is empty, raise ValueError with message "Error: password cannot be empty"
# Keep asking until a valid password is entered

print("=== Task 1: Password Validator ===")
print("Password must be at least 8 characters and contain at least one digit\n")
class WeakPasswordError(Exception):
    pass

def validate_password(prompt):
    while True:
        try:
            password = input(prompt)
            if password == "":
                raise
ValueError("Error: password cannot be empty")

            if len password < 8:
                raise
WeakPasswordError("Password too short: cannot be less than 8 characters")

password = validate_password("Enter your password: ")
print(f"Password accepted: {'*' * len(password)}")
print()