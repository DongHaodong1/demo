# from gettext import find
#
# from base.send_request import Send_Request
# from  tools.read_data import Read_Data
# from public import excel_var
# import pytest
# import json
# class Test_Login:
#     @pytest.mark.parametrize("data",Read_Data().read_excel("CRMEB优惠券删除接口测试用例.xlsx","Sheet1"))
#     def test_login01(self,data):
#         method=data[excel_var.case_method]
#         uri=data[excel_var.case_address]
#         headers=data[excel_var.case_headers]
#         payload=data[excel_var.case_params]
#         request_params=data[excel_var.case_params]
#         response_code=data[excel_var.case_result]
#         case_esp=data[excel_var.case_result]
#         url="http://"+obj.read_ini("venv.ini", "test", "host")+':'+obj.read_ini("venv.ini", "test", "port")+uri
#         if "{" not in url:
#             pass
#         else:
#             start_index=url.find("{")
#             url=url.replace(url[start_index:len(url)-1],request_params)
#         if len(str(headers).split())==0:
#             pass
#         elif len(str(headers))>0:
#             headers=json.loads(headers)
#
#         Send_Request().send_request(method,url,headers=headers,json=json.loads(payload))