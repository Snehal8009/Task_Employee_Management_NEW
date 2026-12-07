
from app.core.security import hash_password, verify_password


# Original password
password = "MyPassword123"

# Convert password into hash
hashed_password = hash_password(password)

print("Hashed password:", hashed_password)

# Verify correct password
is_valid = verify_password(password, hashed_password)

print("Correct password verification:", is_valid)

# Verify incorrect password
is_invalid = verify_password("WrongPassword123", hashed_password)

print("Wrong password verification:", is_invalid)
