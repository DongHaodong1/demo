import pytest
from base.send_request import Send_request
from tools.read_data import Read_Data

def pytest_collection_modifyitems(items):
    for item in items:
        item.name = item.name.encode("utf-8").decode("unicode_escape")
        item._nodeid = item.nodeid.encode("utf-8").decode("unicode_escape")


@pytest.fixture()
def get_token():
    """前台用户token（你原有代码不变）"""
    obj=Read_Data('data')
    uri='/api/front/login'
    method = "POST"
    url='http://'+obj.Read_ini('venv.ini','test','host')+':'+obj.Read_ini('venv.ini','test','port')+uri
    headers = {
        "Content-Type": "application/json"
    }
    payload={
        "account": "18292417675",
        "password": "crmeb@123456"
    }
    r=Send_request().send_request_api(
        method,
        url,
        headers,
        json=payload
    )
    return r.json()['data']['token']


@pytest.fixture()
def get_admin_token():
    """新增：管理员登录token，优惠券删除接口需要后台管理员权限"""
    obj = Read_Data('data')
    host = obj.Read_ini('venv.ini','test','host')
    port = obj.Read_ini('venv.ini','test','port')
    url = f"http://{host}:{port}/api/admin/login"
    headers = {"Content-Type":"application/json"}
    payload = {
        "account":"admin",
        "password":"123456"
    }
    resp = Send_request().send_request_api("POST", url, headers, json=payload)
    return resp.json()["data"]["token"]


@pytest.fixture()
def create_test_coupon(get_admin_token):
    """
    前置fixture：自动创建一张测试优惠券，返回coupon_id
    yield之后兜底删除，无论用例成功失败，清理脏数据
    """
    obj = Read_Data('data')
    host = obj.Read_ini('venv.ini','test','host')
    port = obj.Read_ini('venv.ini','test','port')
    base_url = f"http://{host}:{port}"

    uri = "/api/admin/marketing/coupon/save"
    url = base_url + uri
    headers = {
        "Content-Type":"application/json",
        "Authorization": get_admin_token
    }

    add_body = {
        "title":"自动化测试优惠券",
        "coupon_type":1,
        "money":10,
        "min_price":50,
        "start_time":"2026-08-01 00:00:00",
        "end_time":"2026-12-31 23:59:59"
    }
    resp = Send_request().send_request_api("POST", url, headers, json=add_body)
    res_data = resp.json()
    coupon_id = res_data["data"]["id"]

    yield coupon_id  # 将生成的优惠券id返回给测试函数

    del_uri = f"/api/admin/marketing/coupon/{coupon_id}"
    del_url = base_url + del_uri
    Send_request().send_request_api("DELETE", del_url, headers)
