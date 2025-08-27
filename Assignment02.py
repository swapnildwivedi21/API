from fastapi import FastAPI
from pydantic import BaseModel, field_validator

app = FastAPI()

class Numbers(BaseModel):
    a: float
    b: float
    
    @field_validator('a', 'b')
    def validate_numbers(cls, v):
        if not isinstance(v, (int, float)):
            raise ValueError('must be a number')
        return v

@app.post("/add")
def add(numbers: Numbers):
    return {"result": numbers.a + numbers.b}

@app.post("/subtract")
def subtract(numbers: Numbers):
    return {"result": numbers.a - numbers.b}

@app.post("/multiply")
def multiply(numbers: Numbers):
    return {"result": numbers.a * numbers.b}

@app.post("/divide")
def divide(numbers: Numbers):
    if numbers.b == 0:
        return {"error": "Cannot divide by zero"}
    return {"result": numbers.a / numbers.b}

# To run: uvicorn main:app --reload