from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/sudhanshu/kumar/xyz")#to expose the endpoint
def add(a: int, b: int) -> int:
    return a + b

print(add(3,4))

# @app.post("/subtract")#to expose the endpoint
# def subtract(a: int, b: int) -> int:
#     return a - b

#When u access via browser, it returns {"detail":"Method Not Allowed"} becoz its post method

#using ngrok , this can be exposed to the internet
#uvicorn test:app --reload  
#command: ngrok http 8000

#data will come firstly here , check that numbers are int or not then   call the subtract function
#using pydantic model
class subtractmodel(BaseModel):
    a: int
    b: int

def subtract(a: int, b: int) -> int:
    return a - b

@app.post("/subtract")#to expose the endpoint
def subtract_number(model: subtractmodel) -> int:
    return subtract(model.a, model.b)
