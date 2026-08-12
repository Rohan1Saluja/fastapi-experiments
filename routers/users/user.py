from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/users",tags=["Users"])


@router.get('/')
def get_first():
    data = {
        "name": "John Doe",
        "version": "v0.1.1"
    }

    return data