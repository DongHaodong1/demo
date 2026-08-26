import pytest,os
if __name__ == "__main__":
    pytest.main()
    os.system('allure generate -c -o ./report/html ./report/tmps')

