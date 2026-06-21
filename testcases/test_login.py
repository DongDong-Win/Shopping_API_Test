import pytest
import allure

from utils import http_client, logger, validator, data_loader

#登陆测试

@allure.feature("用户管理")
@allure.story("登录功能")
class TestLogin:

    #登录接口测试
    @pytest.mark.parametrize("case",data_loader.load_test_cases('login_data.yaml'))
    def test_login(self, case):
        #case : name,description,request,expected,validate_schema

        #Allure报告：添加测试用例标题与描述
        allure.dynamic.title(case['name'])
        allure.dynamic.description(case['description'])

        logger.info(f"开始执行测试用例：{case['name']}")

        #1.发送登录请求
        with allure.step("发送登录请求"):
            logger.info(f"请求数据：{case['request']}")
            response = http_client.post('/login',json=case['request'])

        #2.验证响应状态码
        with allure.step("验证响应状态码"):
            assert response.status_code == case['expected']['code'],\
                f"状态码不匹配：期望{case['expected']['code']},实际{response.status_code}"
            logger.info(f"状态码验证通过：{response.status_code}")
        #3.验证响应消息
        with allure.step("验证响应消息"):
            response_data = response.json()
            assert response_data['message'] == case['expected']['message'],\
                f"消息不匹配：期望{case['expected']['message']},实际{response_data['message']}"
            logger.info(f"消息验证通过：{response_data['message']}")
        #4.Schema校验（仅成功）
        if case.get('validate_schema',False):
            with allure.step("JSON Schema校验"):
                validator.validate_login_response(response_data)
                logger.info("Schema校验通过")
        #5.保存token(登陆成功)
        if case['expected']['code'] == 200:
            with allure.step("保存登录Token"):
                token = response_data['data']['token']
                http_client.set_token(token)
                logger.info(f"Token已保存：{token[:20]}...")
                #token保存到Allure报告中
                allure.attach(
                    token,
                    name="登录Token",
                    attachment_type=allure.attachment_type.TEXT
                )

        logger.info(f"测试用例执行完成：{case['name']}")