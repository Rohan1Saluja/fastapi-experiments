from fastapi import APIRouter
from services.user.user_service import UserService
from fastapi.responses import JSONResponse

router = APIRouter(prefix="/api/v1/users",tags=["Users"])

_user_service = UserService()


@router.get('/')
def get_first():
    data = {
        "name": "John Doe",
        "version": "v0.1.1"
    }

    return data

@router.get("/{id}")
def get_user_by_id(id:str):
    data = _user_service.get_user_by_id(user_id=id)
    return JSONResponse(content=data, status_code=data["status"])