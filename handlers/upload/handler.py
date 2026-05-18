import json
import uuid
from handlers.common.aws_clients import s3_client, dynamodb
from handlers.common.response import success, error
from handlers.common.validators import validate_upload

BUCKET = "instagram-images"
TABLE = "images"

def lambda_handler(event, context):

    try:
        body = json.loads(event["body"])
        validate_upload(body)

        image_id = str(uuid.uuid4())

        s3_client().put_object(
            Bucket=BUCKET,
            Key=image_id,
            Body=body["image"]
        )

        table = dynamodb().Table(TABLE)

        table.put_item(Item={
            "image_id": image_id,
            "user_id": body["user_id"],
            "tags": body["tags"]
        })

        return success({"image_id": image_id})

    except Exception as e:
        return error(str(e))