from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token
)

# 1. Password hashing
password = "hello123"
hashed = hash_password(password)

print("Hashed password:", hashed)

# 2. Password verification
print("Correct password:", verify_password("hello123", hashed))
print("Wrong password:", verify_password("hello456", hashed))

# 3. JWT generation
data = {
    "sub": "15",
    "role": "Support"
}

token = create_access_token(data)

print("JWT Token generated successfully:", bool(token))

# 4. JWT decoding
decoded_data = decode_access_token(token)

print("Decoded token:", decoded_data)

# 5. Invalid JWT testing
try:
    decode_access_token("invalid_token")

except ValueError as e:
    print("Error:", e)