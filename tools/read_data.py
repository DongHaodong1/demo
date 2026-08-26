import json
from public.get_path import *
from configparser import ConfigParser
from base.send_request import Send_request

import requests
import pandas


class Read_Data():
    def __init__(self, dirname):
        self.dirname = dirname

    def Read_json(self, filename):
        file = Get_File_Path(self.dirname, filename)
        with open(file, 'r', encoding='utf-8') as f:
            return json.load(f)

    def Read_ini(self, filename, section_name, option_name):
        file = Get_File_Path('config', filename)
        conf = ConfigParser()
        conf.read(file)
        return conf.get(section_name, option_name)

    def Read_csv(self, filename):
        file = Get_File_Path(self.dirname, filename)

    def Read_excel(self, filename, sheetname):
        file = Get_File_Path(self.dirname, filename)
        pd_data = pandas.read_excel(file, sheetname)
        return pd_data.to_dict(orient='records')

# data=Read_Data('data').Read_excel('api_text.xlsx','login')
# print(data)


























