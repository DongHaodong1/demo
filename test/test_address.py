from base.send_request import Send_request
from tools.read_data import Read_Data
from public import excel_var
import pytest
import json
from jsonpath import jsonpath
import logging
import allure
log = logging.getLogger()
@allure.epic("crmeb")
@allure.feature("地址管理")
@allure.story("添加地址")

class Test_Address:

    @pytest.mark.parametrize('excel_data', Read_Data('data').Read_excel('CRMEB优惠券.xlsx', 'Sheet1'))  # 取数据
    def test_address_001(self, excel_data, get_token):
        title=excel_data[excel_var.case_name]
        log.info(f"当前运行用例标题为：{title}")
        obj = Read_Data('data')
        method = excel_data[excel_var.case_method]
        log.info(f"当前运行用例请求方法为：{method}")
        uri = excel_data[excel_var.case_uri]
        headers = excel_data[excel_var.case_header]
        pyload = excel_data[excel_var.case_payload]
        request_param = excel_data[excel_var.case_address]
        log.info(f"当前状态的预期响应状态码为：{request_param}")
        case_code = excel_data[excel_var.case_code]
        log.info(f"当前运行用例请求参数为：{case_code}")
        case_result = excel_data[excel_var.case_result]
        log.info(f"当前状态的预期响应结果为：{case_result}")
        url = 'http://' + obj.Read_ini('venv.ini', 'test', 'host') + ':' + obj.Read_ini('venv.ini', 'test','port') + uri
        if "{" not in url:
            pass
        else:
            start_index = url.find('{')
            url = url.replace(url[start_index:len(url) - 1], request_param)
            log.info(f"当前运行用例请求地址为：{url}")
        if len(str(headers).split()) == 0:
            pass
        elif len(str(headers)) > 0:
            headers = json.loads(headers)
            headers['Authori-zation'] = get_token
            log.info(f"当前运行用例请求头为：{headers}")

        if len(str(pyload).split()) == 0:
            pass
        elif len(str(pyload)) > 0:
            pyload = pyload
            log.info(f"当前运行用例请求参数为：{pyload}")

        def case_assert(r):
            # log.info(f"当前运行用例响应状态码为：{r.status_code}")
            # assert r.status_code == case_code
            log.info(f"当前运行用例响应内容为：{r.json()}")
            # assert case_result in jsonpath(r.json(), "$..message")

        if method == 'GET':
            r = Send_request().send_request_api(
                method='GET',
                url=url,
                headers=headers,
                params=json.loads(pyload)
                # json=json.loads(json),
            )
            case_assert(r)
        elif method == 'POST':
            r = Send_request().send_request_api(
                method='POST',
                url=url,
                headers=headers,
                json=json.loads(pyload)
            )
            case_assert(r)
