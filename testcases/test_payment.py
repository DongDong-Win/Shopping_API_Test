import pytest
import allure
from utils import http_client, logger, validator, data_loader

#支付测试
@allure.feature("支付管理")
@allure.story("支付功能")
class TestPayment:

    #支付测试用例
    @pytest.mark.parametrize("case",data_loader.load_test_cases('payment_data.yaml'))
    def test_payment(self,case):
        # Allure报告设置
        allure.dynamic.title(case['name'])
        allure.dynamic.description(case['description'])

        logger.info(f"开始执行测试用例: {case['name']}")

        # 步骤1：发送支付请求
        with allure.step("发送支付请求"):
            logger.info(f"请求数据: {case['request']}")
            response = http_client.post('/payment', json=case['request'])

        # 步骤2：验证响应状态码
        with allure.step("验证响应状态码"):
            assert response.status_code == case['expected']['code'], \
                f"状态码不匹配: 期望 {case['expected']['code']}, 实际 {response.status_code}"
            logger.info(f"状态码验证通过: {response.status_code}")

        # 步骤3：验证响应消息
        with allure.step("验证响应消息"):
            response_data = response.json()
            assert response_data['message'] == case['expected']['message'], \
                f"消息不匹配: 期望 {case['expected']['message']}, 实际 {response_data['message']}"
            logger.info(f"消息验证通过: {response_data['message']}")

        # 步骤4：Schema校验（仅对成功用例）
        if case.get('validate_schema', False):
            with allure.step("JSON Schema校验"):
                validator.validate_payment_response(response_data)
                logger.info("Schema校验通过")

                # 将支付信息添加到Allure报告
                payment_data = response_data['data']
                allure.attach(
                    f"支付ID: {payment_data['payment_id']}\n"
                    f"状态: {payment_data['status']}\n"
                    f"交易号: {payment_data.get('transaction_id', 'N/A')}",
                    name="支付信息",
                    attachment_type=allure.attachment_type.TEXT
                )

        logger.info(f"测试用例执行完成: {case['name']}")