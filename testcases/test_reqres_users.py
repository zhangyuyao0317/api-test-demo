import requests

# 替换成你自己的 ReqRes API Key
API_KEY = "reqres_8a2a72f2ba0d41cb94de1bf6d996d521"
BASE_URL = "https://reqres.in/api"
HEADERS = {"x-api-key": API_KEY}

def test_list_users():
    """列表查询：断言状态码200，data长度大于0"""
    url = f"{BASE_URL}/users?page=2"
    response = requests.get(url, headers=HEADERS)
    assert response.status_code == 200
    data = response.json()
    assert len(data["data"]) > 0

def test_get_user_detail():
    """详情查询：断言状态码200，返回用户id=2"""
    url = f"{BASE_URL}/users/2"
    response = requests.get(url, headers=HEADERS)
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["id"] == 2

def test_get_user_not_found():
    """异常详情：查询不存在用户，断言404"""
    url = f"{BASE_URL}/users/999"
    response = requests.get(url, headers=HEADERS)
    assert response.status_code == 404