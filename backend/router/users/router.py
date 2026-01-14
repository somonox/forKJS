from fastapi import APIRouter
from starlette.responses import JSONResponse

from backend.feature.users.models import LoginUser

router = APIRouter(prefix="/users", tags=["users"])

# Temp login
users = []
users.append(LoginUser(username='admin', password=''))
users.append(LoginUser(username='user1', password='password1'))

@router.post("/login")
def login(user: LoginUser):
    found_user = users.index(user)
    if found_user == -1:
        return JSONResponse(status_code=401, content={"message": "Invalid credentials"})

    resp = JSONResponse(status_code=200, content={"message": "Login successful"})
    resp.set_cookie("username", user.username, httponly=True)

    return resp