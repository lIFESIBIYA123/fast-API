from passlib.context import CryptContext


# pwd_context =CryptContext(schemes=["bcrypt"], deprecated="auto")
pwd_context = CryptContext(
    schemes=["argon2"],
    deprecated="auto"
)

def hash(password: str):
    return pwd_context.hash(password)
