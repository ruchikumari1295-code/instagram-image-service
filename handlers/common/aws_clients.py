import boto3
import os

ENDPOINT = os.getenv("AWS_ENDPOINT")

def s3_client():
    return boto3.client("s3", endpoint_url=ENDPOINT)

def dynamodb():
    return boto3.resource("dynamodb", endpoint_url=ENDPOINT)