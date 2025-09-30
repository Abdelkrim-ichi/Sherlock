from pydantic import BaseModel, EmailStr

class UserCreateDto(BaseModel):
    email: EmailStr
    password: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
