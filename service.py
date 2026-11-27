from datetime import datetime
from typing import Dict, Optional
from models import UserCreate, UserResponse, UserListResponse, UserUpdate


class UserService:

    def __init__(self):
        self.users: Dict[str, dict] = {}
        self.counter: int = 1

    def create_user(self, user_create: UserCreate) -> UserResponse:

        for existing_user in self.users.values():
            if existing_user["email"] == user_create.email:
                raise ValueError("Email already exists")

        user_id = self.counter
        new_user = {
            "id" : user_id,
            "name" : user_create.name,
            "email" : user_create.email,
            "age" : user_create.age,
            "role" : user_create.role,
            "created_at" : datetime.now(),
            "updated_at" : None
        }

        self.users[str(user_id)] = new_user
        self.counter += 1
        return UserResponse(**new_user)

    def get_user(self, user_id) -> Optional[UserResponse]:
        resp = self.users.get(user_id)
        if resp is None:
            raise ValueError("User Not found")
        return UserResponse(**resp)

    def list_users(self, offset: int = 0, limit: int = 10) -> UserListResponse:

        user_list = [UserResponse(**user) for user in self.users.values()]
        return UserListResponse(users=user_list[offset : offset + limit + 1],
                                total=len(user_list),
                                offset=offset,
                                limit=limit
                                )

    def replace_user(self, user_id: int, user_data: UserCreate) -> Optional[UserResponse]:

        self.get_user(user_id)

        update_user = {
            "id" : user_id,
            "name": user_data.name,
            "email": user_data.email,
            "age": user_data.age,
            "role": user_data.role,
            "created_at": datetime.now(),
            "updated_at": datetime.now()
        }

        self.users[str(user_id)] = update_user

        return UserResponse(**update_user)

    def partial_update(self, user_id: int, user: UserUpdate) -> Optional[UserUpdate]:

        for existing_user in self.users.values():
            if existing_user["id"] == user_id:

                update_user = user.model_dump(exclude_unset=True)
                existing_user.update(update_user)

                return UserUpdate(**update_user)
        return None

    def delete_user(self, user_id: int):

        self.get_user(user_id)

        return self.users.pop(str(user_id))

