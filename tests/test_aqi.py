from aqi import pm25_aqi, category

def test_aqi_zero():
    assert pm25_aqi(0) == 0

def test_aqi_good_boundary():
    assert pm25_aqi(12.0) <= 50

def test_category_hazardous():
    assert category(401) == "Hazardous"
