from handlers.common.aws_clients import s3_client, dynamodb
from handlers.common.response import success, error

BUCKET = "instagram-images"
TABLE = "images"

def lambda_handler(event, context):

    image_id = event["pathParameters"]["id"]

    table = dynamodb().Table(TABLE)

    resp = table.get_item(Key={"image_id": image_id})

    if "Item" not in resp:
        return error("Not found", 404)

    s3_client().delete_object(
        Bucket=BUCKET,
        Key=image_id
    )

    table.delete_item(Key={"image_id": image_id})

    return success({"deleted": image_id})