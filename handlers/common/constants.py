import os

# ==============================
# AWS RESOURCES
# ==============================

S3_BUCKET_NAME = os.getenv(
    "S3_BUCKET_NAME",
    "instagram-images"
)

DYNAMODB_TABLE_NAME = os.getenv(
    "DYNAMODB_TABLE_NAME",
    "images"
)

AWS_REGION = os.getenv(
    "AWS_REGION",
    "us-east-1"
)

AWS_ENDPOINT = os.getenv(
    "AWS_ENDPOINT",
    "http://localhost:4566"
)

# ==============================
# API CONFIG
# ==============================

DEFAULT_PAGE_SIZE = 10

MAX_PAGE_SIZE = 100

# ==============================
# VALIDATIONS
# ==============================

SUPPORTED_IMAGE_TYPES = [
    "image/jpeg",
    "image/png",
    "image/jpg"
]

MAX_IMAGE_SIZE_MB = 10

# ==============================
# RESPONSE MESSAGES
# ==============================

IMAGE_NOT_FOUND = "Image not found"

IMAGE_DELETED = "Image deleted successfully"

INVALID_REQUEST = "Invalid request"

UPLOAD_SUCCESS = "Image uploaded successfully"

# ==============================
# HTTP STATUS CODES
# ==============================

HTTP_200_OK = 200

HTTP_201_CREATED = 201

HTTP_400_BAD_REQUEST = 400

HTTP_404_NOT_FOUND = 404

HTTP_500_INTERNAL_SERVER_ERROR = 500