import json
from handlers.common.aws_clients import s3_client, dynamodb
from handlers.common.response import success, error

BUCKET = "instagram-images"
TABLE = "images"

def lambda_handler(event, context):

    image_id = event["pathParameters"]["id"]

    table = dynamodb().Table(TABLE)

    resp = table.get_item(Key={"image_id": image_id})

    if "Item" not in resp:
        return error("Image not found", 404)

    obj = s3_client().get_object(
        Bucket=BUCKET,
        Key=image_id
    )

    image_data = obj["Body"].read().decode()

    return success({
        "metadata": resp["Item"],
        "image": image_data
    })