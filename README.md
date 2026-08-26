# demo
# CRMEB电商接口自动化测试框架

## 项目简介
基于 `pytest` 搭建 CRMEB 电商平台接口自动化测试框架。
实现接口请求封装、yaml数据驱动、日志打印、Allure可视化报告；覆盖登录、收货地址等业务接口，用于软件测试接口自动化练习。

## 技术栈
- Python 3.10
- pytest 测试框架
- requests 接口发送
- PyYAML 用例数据驱动
- allure‑pytest 生成测试报告
- logging 日志模块

## 项目目录说明
- **base/**：底层公共封装，send_request.py封装requests请求方法
- **config/**：配置目录，存放数据库、环境配置
- **data/**：yaml、excel测试用例数据
- **public/**：公共路径、公共变量工具
- **tools/**：工具模块，读取yaml、excel文件
- **test/**：pytest测试用例脚本
- **log/**：运行日志输出目录
- **report/**：allure测试报告输出目录
- conftest.py：pytest夹具，全局前置后置
- pytest.ini：pytest全局配置

## 项目运行
1. 安装依赖
```bash
pip install -r requirements.txt
2. 执行全部用例
pytest
生成 Allure 测试报告
pytest --alluredir=report/tmp
allure generate report/tmp -o report/html --clean

## 终端执行全套命令
```bash
# 取消git追踪不需要上传的目录（本地文件保留，仅从git版本移除）
git rm -r --cached .idea
git rm -r --cached __pycache__
git rm -r --cached .venv
git rm -r --cached log
git rm -r --cached report

# 添加更新后的忽略文件和README
git add .gitignore
git add README.md

# 提交
git commit -m "适配真实目录，完善README，过滤IDE、日志、报告、虚拟环境"

#推送到github
git push
