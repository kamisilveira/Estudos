from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import app.models as models
import app.schemas as schemas
from app.database import engine, get_db
from app.crud import user_crud


models.Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="API de Cadastro de Usuários",
    description="Uma API CRUD completa",
    version="1.0.0"
)


@app.post("/users/", 
          response_model=schemas.UserResponse, 
          status_code=status.HTTP_201_CREATED,
          summary="Criar novo usuário",
          tags=["Users"])
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return user_crud.create_user(db, user)

@app.get("/users/", 
         response_model=List[schemas.UserResponse],
         summary="Listar todos os usuários",
         tags=["Users"])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return user_crud.get_users(db, skip=skip, limit=limit)

@app.get("/users/{user_id}", 
         response_model=schemas.UserResponse,
         summary="Buscar usuário por ID",
         tags=["Users"])
def read_user(user_id: int, db: Session = Depends(get_db)):
    return user_crud.get_user(db, user_id)

@app.put("/users/{user_id}", 
         response_model=schemas.UserResponse,
         summary="Atualizar usuário",
         tags=["Users"])
def update_user(user_id: int, user: schemas.UserUpdate, db: Session = Depends(get_db)):
    return user_crud.update_user(db, user_id, user)

@app.delete("/users/{user_id}", 
            summary="Deletar usuário",
            tags=["Users"])
def delete_user(user_id: int, db: Session = Depends(get_db)):
    return user_crud.delete_user(db, user_id)

@app.get("/health", 
         summary="Health Check",
         tags=["System"])
def health_check():
    return {"status": "healthy", "message": "está funcionando!"}

@app.get("/", 
         summary="Informações da API",
         tags=["System"])
def root():
    return {
        "message": "Bem-vindo à API de Cadastro de Usuários",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }

if name == "main":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)