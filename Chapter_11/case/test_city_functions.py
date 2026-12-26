from city_functions import city_country

def test_city_country():
    """测试函数city_country()是否可以处理beking, china这样的参数"""
    message = city_country('beking', 'china')
    assert message == "Beking, China - population 5000000"

def test_city_country_population():
    """测试函数是否能够处理beking, china, 1000000这样的参数"""
    message = city_country('beking', 'china', 1000000)
    assert message == "Beking, China - population 1000000"












