from fastapi import APIRouter,HTTPException
from app.models.user import User,UpdateUser
from app.services import user


# setup up router

router=APIRouter(prefix="/users",tags=["Users"])

@router.get("/")    
def get_users():
    return user.get_all_users()

@router.get("/{user_id}")
def get_user(user_id:int):
    return user.get_user_by_id(user_id)

@router.post("/",status_code=201)
def create_user(u:User):
    return user.create_user(u)

