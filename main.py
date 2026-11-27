from fastapi import FastAPI
from starlette.exceptions import HTTPException

from models import UserCreate, UserResponse, UserListResponse, UserUpdate
from service import UserService

app = FastAPI(title="User Service APIs")

user_service = UserService()

@app.post("/users", response_model=UserResponse, status_code=201)
def create_user(user_create: UserCreate) -> UserResponse:

    try:
        resp = user_service.create_user(user_create)
        return resp

    except ValueError as e:
        raise HTTPException(status_code=409, detail=f"{str(e)}")


@app.get("/users{user_id}", response_model=UserResponse, status_code=200)  #path parameter
def get_user_by_id(user_id: int):

    try:
        return user_service.get_user(user_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail="User not Found")

@app.get("/users", response_model=UserListResponse, status_code=200)
def get_all_users(offset: int = 0, limit: int = 10) -> UserListResponse:
    return user_service.list_users(offset, limit)

@app.put("/users")
def replace_user(user_id: int, user: UserCreate):
    return user_service.replace_user(user_id, user)

@app.patch("/users/{user_id}")
def partial_update(user_id: int, user: UserUpdate):
    return user_service.partial_update(user_id, user)

@app.delete("/users{user_id}")
def delete_user(user_id: int):
    return user_service.delete_user(user_id)
