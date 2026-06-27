from flask import Blueprint
from flask import request
from flask import jsonify

import os
import uuid

upload_bp = Blueprint(
    "upload",
    __name__,
    url_prefix="/api/upload"
)

UPLOAD_FOLDER = "uploads"


@upload_bp.route("/", methods=["POST"])
def upload_file():

    if "image" not in request.files:

        return jsonify({
            "message":"No image uploaded"
        }),400

    image = request.files["image"]

    filename = str(uuid.uuid4()) + "_" + image.filename

    filepath = os.path.join(
        UPLOAD_FOLDER,
        filename
    )

    image.save(filepath)

    return jsonify({
        "filepath": filepath
    })