from pydantic import BaseModel
from typing import Optional

# pydantic models =schema/type validation(zod,joi in node)

class User(BaseModel):
    id:Optional[int]=None
    name:str
    email:str
    age:int

class UpdateUser(BaseModel):
    name:Optional[str]=None
    email:Optional[str]=None
    age:Optional[int]=None

    