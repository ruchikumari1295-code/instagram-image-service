def validate_upload(body):
    required = ["image", "user_id", "tags"]

    for r in required:
        if r not in body:
            raise ValueError(f"{r} is required")