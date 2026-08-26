import jsonpath
import yaml
import pytest
from base.send_request import Send_request
from tools.read_data import Read_Data

obj = Read_Data("data")
host = obj.Read_ini('venv.ini','test','host')
port = obj.Read_ini('venv.ini','test','port')
BASE_URL = f"http://{host}:{port}"

def get_yaml_case():

    with open("./data/address.yaml","r",encoding="utf-8") as f:
        return yaml.safe_load(f)

class Test_AddressYaml:
    def test_address_001(self, create_test_coupon, get_admin_token):
        coupon_id = create_test_coupon
        case_list = get_yaml_case()

        for case in case_list:

            case["case_uri"] = case["case_uri"].replace("{coupon_id}", str(coupon_id))
            full_url = BASE_URL + case["case_uri"]

            headers = eval(case["case_header"])
            headers["Authorization"] = get_admin_token

            payload = case["case_payload"]
            if payload and payload.strip()!="":
                json_data = eval(payload)
            else:
                json_data = None

            resp = Send_request().send_request_api(
                method=case["case_method"],
                url=full_url,
                headers=headers,
                json=json_data
            )
            print(f"【用例】{case}")
            print(f"响应:{resp.text}")

            assert resp.status_code == case["case_code"]
            msg_result = jsonpath.jsonpath(resp.json(), "$..message")
            assert case["case_result"] in msg_result
