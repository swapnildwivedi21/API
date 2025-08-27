from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, field_validator

app = FastAPI()

class User(BaseModel):
    username: str
    email: EmailStr
    password: str
    
    @field_validator('email')
    def validate_email(cls, v):
        if '@' not in str(v) or '.' not in str(v):
            raise ValueError('Invalid email format')
        return v
    
    @field_validator('password')
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters')
        return v

@app.post("/register")
def register(user: User):
    return {"message": "User registered successfully"}

# To run: uvicorn main:app --reload
# Install: pip install fastapi uvicorn email-validator