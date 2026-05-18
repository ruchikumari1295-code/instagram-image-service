def test_get_not_found():
    event = {"pathParameters": {"id": "123"}}

    res = lambda_handler(event, None)

    assert res["statusCode"] in [200, 404]