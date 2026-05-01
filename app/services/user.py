from app.models.user import User,UpdateUser;

# In memory storage
fake_db:list[User]=[
    User(id=1,name="Rohit",email="user1@gmail.com",age=22),
    User(id=2,name="Mohit",email="user2@gmail.com",age=23)
]


def get_all_users():
    return fake_db;

def get_user_by_id(user_id:int):
    return next((u for u in fake_db if u.id==user_id),None)


def create_user(user:User):
    user.id=len(fake_db)+1
    fake_db.append(user)
    return user

    