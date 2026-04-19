import string

def check_password(password):
    strength = 0

    if len(password) >= 8:
        strength += 1

    if any(char.isdigit() for char in password):
        strength += 1

    if any(char.isupper() for char in password):
        strength += 1

    if any(char in string.punctuation for char in password):
        strength += 1

    if strength == 4:
        return "Strong Password 💪"
    elif strength == 3:
        return "Moderate Password 👍"
    else:
        return "Weak Password ❌"


print("🔐 Password Strength Checker")

user_password = input("Enter your password: ")
result = check_password(user_password)

print("Result:", result)