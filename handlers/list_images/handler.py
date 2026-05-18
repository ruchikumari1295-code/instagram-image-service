import json
from handlers.common.aws_clients import dynamodb
from handlers.common.response import success

TABLE = "images"

def lambda_handler(event, context):

    table = dynamodb().Table(TABLE)

    resp = table.scan()

    items = resp.get("Items", [])

    # filter support
    query = event.get("queryStringParameters") or {}

    user_id = query.get("user_id")
    tag = query.get("tag")

    if user_id:
        items = [i for i in items if i.get("user_id") == user_id]

    if tag:
        items = [i for i in items if tag in i.get("tags", [])]

    return success({"images": items})