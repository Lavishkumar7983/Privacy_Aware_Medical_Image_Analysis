import os

class Config:

    SECRET_KEY = "medical_secret_key"

    JWT_SECRET = "jwt_secret_key"

    MONGO_URI = "mongodb://localhost:27017"

    DATABASE_NAME = "medical_analysis"

    UPLOAD_FOLDER = "uploads"

    REPORT_FOLDER = "reports"

    MODEL_PATH = "ai_model/model.h5"

    AES_KEY = b'12345678901234567890123456789012'