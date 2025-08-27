from fastapi import FastAPI
from pydantic import BaseModel, field_validator

app = FastAPI()

class Numbers(BaseModel):
    a: int
    b: int
    
    @field_validator('a', 'b')
    def validate_both(cls, v):
        if not isinstance(v, int):
            raise ValueError('must be an integer')
        return v

@app.post("/multiply")
def multiply(numbers: Numbers):
    result = numbers.a * numbers.b
    return {"result": result}

# To run: uvicorn main:app --reload