from src.main.api.models.base_model import BaseModel

class User(BaseModel):
    username : str
    password : str



class LoginUserRequest(BaseModel):
    username : str
    password : str