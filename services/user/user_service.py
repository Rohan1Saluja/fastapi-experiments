import json
from fastapi import status
from pathlib import Path
from utils.responses import send_response

class UserService:
    def __init__(self):
        users_file = (
            Path(__file__).resolve().parents[1]
            / "resources"
            / "students"
            / "students.json"
        )

        with users_file.open("r",encoding="utf-8") as file:
            self.users = json.load(file)


    def get_users(self):
        return self.users

    def get_user_by_id(self, user_id: str):
        try:
            user_data = next(
                        (user for user in self.users if user["id"] == user_id)
                    )
            return send_response(data=user_data,status_code=status.HTTP_200_OK, message="Successully fetched user data")
        except:
            return send_response({},status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, message="Failed to fetch user data")