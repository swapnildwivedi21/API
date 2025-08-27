from fastapi import FastAPI
from pydantic import BaseModel

#pydantic is used for data validation and settings management using python type annotations
app = FastAPI()
#fastapi is used to create api

user_db = {
    1:{"name":"sudhanshu","age":24},
    2:{"name":"Amrendra","age":25},
    3:{"name":"Mustafa","age":28}
}

class User(BaseModel):
    name: str
    age: int

@app.put("/users/{user_id}")
def user_update(user_id:int , user:User):
    if user_id in user_db:
        user_db[user_id] = user
        return {"message":"User updated successfully","user":user_db[user_id]}
    else:
        return {"Error":"User not found"}

@app.delete("/users/{user_id}")    
def delete_user(user_id:int):
    if user_id in user_db:
        del user_db[user_id] #user_id[2]
        return {"message":"User deleted successfully"}
    else:
        return {"Error":"User not found"}    
