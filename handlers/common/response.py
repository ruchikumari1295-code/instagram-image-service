import json

def success(body, code=200):
    return {
        "statusCode": code,
        "body": json.dumps(body)
    }

def error(message, code=400):
    return {
        "statusCode": code,
        "body": json.dumps({"error": message})
    }