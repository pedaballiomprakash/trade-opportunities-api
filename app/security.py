from fastapi import Header, HTTPException
import jwt

SECRET_KEY = "secret123"

def verify_token(authorization: str = Header(...)):
    try:
        scheme, token = authorization.split()
        if scheme.lower() != "bearer":
            raise ValueError()
        jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return token
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or missing token")
