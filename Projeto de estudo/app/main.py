from fastapi import FastApi, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = fastAPI()

#validação
class UserCreate(BaseModel):
    name: str
    email: str
    age: Optional[int] = None

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    age: Optional[int] = None

# bacos de dados = database
users_db = []
current_id = 0

# criando um usuario
@app.post("/users/", response_model=UserResponse)

def create_user(user: UserCreate):
    global current_id
    new_user = {
        "id": current_id,
        "name": user.name,
        "email": user.email,
        "age": user.age
    }
    users_db.append(new_user)
    current_id += 1
    return new_user

# lista de usuarios
@app.get("/users/", response_model=List[UserResponse])
def read_users():
    return users_db

#Buscar usuario por ID
@app.get("/users/{user_id}", response_model=UserResponse)
def read_user(user_id: int):
    for user in users_db:
        if user["id"] == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")

# atualizar usuario
@app.put("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, updated_user: UserCreate):
    for index, user in enumerate(users_db):
        if user["id"] == user_id:
            users_db[index] = {"id": user_id, **updated_user.dict()}
            return users_db[index]
    raise HTTPException(status_code=404, detail="User not found")

# deletar usuario
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    for index, user in enumerate(users_db):
        if user["id"] == user_id:
            deleted_user = users_db.pop(index)
            return {"message": f"User {deleted_user['name']} deleted"}
    raise HTTPException(status_code=404, detail="User not found")

