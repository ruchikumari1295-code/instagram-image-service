from handlers.list_images.handler import lambda_handler

def test_list():

    res = lambda_handler({}, None)

    assert "images" in res["body"]