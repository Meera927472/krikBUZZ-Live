from typing import Literal
from pydantic import BaseModel, Field
class Signup(BaseModel):
    email: str = Field(pattern=r"^\S+@\S+\.\S+$"); password: str = Field(min_length=6); name: str = Field(min_length=1, max_length=30)
class Login(BaseModel):
    email: str; password: str
class Prediction(BaseModel):
    innings: int; over: int; bucket: Literal["0-5", "6-10", "11+"]
class Chat(BaseModel):
    text: str = Field(min_length=1, max_length=300)
class Ask(BaseModel):
    question: str = Field(min_length=1, max_length=300)
