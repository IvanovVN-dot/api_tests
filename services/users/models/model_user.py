from pydantic import BaseModel


class UserInfo(BaseModel):
    email: str
    name: str


class RegisterSuccessResponse(BaseModel):
    success: bool
    user: UserInfo
    accessToken: str
    refreshToken: str


class LoginSuccessResponse(BaseModel):
    success: bool
    accessToken: str
    refreshToken: str
    user: UserInfo


class ErrorResponse(BaseModel):
    success: bool
    message: str
