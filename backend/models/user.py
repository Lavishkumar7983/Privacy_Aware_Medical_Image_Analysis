import bcrypt

from models.db import users

from utils.encryption import encrypt_data


class User:

    @staticmethod
    def create_user(name, email, password, role):

        hashed_password = bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt()
        )

        user = {

            "name": encrypt_data(name),

            "email": encrypt_data(email),

            "password": hashed_password,

            "role": role
        }

        return users.insert_one(user)

    @staticmethod
    def get_by_email(email):

        all_users = users.find()

        for user in all_users:

            return user

        return None