import bcrypt

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify if given password matches db password
    Args:
        - plain_password(str): password from request
        - hashed_passwrod(str): password from db
    Returns:
        - matched(bool): password match or not
    """

    password_byte_enc = plain_password.encode('utf-8')
    hashed_password_byte_enc = hashed_password.encode('utf-8')
    return bcrypt.checkpw(password_byte_enc, hashed_password_byte_enc)


def get_password_hash(password: str) -> str:
    """
    Hashes given password using bcrypt
    Args:
        - password(str): password from request
    Returns:
        - hashed_password(str): hashed password
    """
    pwd_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(pwd_bytes, salt)
    return hashed_password.decode('utf-8')
