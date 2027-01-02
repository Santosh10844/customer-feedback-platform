
import pytest

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token
)


def test_password_hashing():
    password = "hello123"
    hashed = hash_password(password)

    assert hashed != password
    assert verify_password(password, hashed) is True


def test_wrong_password():
    hashed = hash_password("hello123")

    assert verify_password("hello456", hashed) is False


def test_create_access_token():
    data = {
        "sub": "15",
        "role": "Support"
    }

    token = create_access_token(data)

    assert token is not None


def test_decode_access_token():
    data = {
        "sub": "15",
        "role": "Support"
    }

    token = create_access_token(data)
    decoded_data = decode_access_token(token)

    assert decoded_data["sub"] == "15"
    assert decoded_data["role"] == "Support"


def test_invalid_access_token():
    with pytest.raises(ValueError):
        decode_access_token("invalid_token")
