from flask import Blueprint
from flask import request
from flask import jsonify

import bcrypt

from models.user import User
from models.db import users

from utils.jwt_helper import generate_token
from utils.encryption import encrypt_data
from utils.logger import write_log

auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/api/auth"
)


@auth_bp.route("/register", methods=["POST"])
def register():

    data = request.json

    name = data["name"]

    email = data["email"]

    password = data["password"]

    role = data["role"]

    User.create_user(
        name,
        email,
        password,
        role
    )

    write_log(
        f"User Registered : {email}"
    )

    return jsonify({
        "message": "Registration Successful"
    })


@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.json

    email = data["email"]

    password = data["password"]

    encrypted_email = encrypt_data(email)

    user = users.find_one({
        "email": encrypted_email
    })

    if not user:

        return jsonify({
            "message": "User Not Found"
        }), 404

    if not bcrypt.checkpw(
        password.encode(),
        user["password"]
    ):

        return jsonify({
            "message": "Invalid Password"
        }), 401

    token = generate_token(
        user["_id"]
    )

    write_log(
        f"Login : {email}"
    )

    return jsonify({
        "token": token,
        "role": user["role"]
    })