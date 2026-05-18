from handlers.upload.handler import lambda_handler

def test_upload_success():

    event = {
        "body": '{"image":"abc","user_id":"u1","tags":["a"]}'
    }

    res = lambda_handler(event, None)

    assert res["statusCode"] == 200