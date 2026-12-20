from app.core.security import hash_password, verify_password

password = "hello123"

hashed = hash_password(password)

print("Hashed password:", hashed)
print("Correct password:", verify_password("hello123", hashed))
print("Wrong password:", verify_password("hello456", hashed))