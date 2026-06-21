import pytest
import allure
import requests
from utils import logger, http_client
from config import config


#pytest配置

#会话级fixture，自动使用
@pytest.fixture(scope="session",autouse=True)
def setup_session():
    logger.info("=" * 50)
    logger.info("测试会话开始")
    logger.info("=" * 50)

    yield  # ---测试执行的分割点---

    logger.info("=" * 50)
    logger.info("测试会话结束")
    logger.info("=" * 50)

#函数级fixture，自动使用
@pytest.fixture(scope="function",autouse=True)
def setup_function():
    logger.info("-" * 50)
    logger.info("测试用例开始")

    #重置Mock服务器的订单状态
    try:
        from config import config
        base_url = config.base_url.replace('/api', '')
        requests.post(f"{base_url}/api/reset")
    except:
        pass

    yield  # ---测试执行的分割点---

    logger.info("测试用例结束")
    logger.info("-" * 50)

#pytest钩子函数 ==> 获取测试结果，在Allure报告中添加信息
@pytest.hookimpl(tryfirst=True,hookwrapper=True)
def pytest_runtest_makereport(item,call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        #记录测试结果
        if report.passed:
            logger.info(f"测试通过：{item.name}")
        elif report.failed:
            logger.error(f"测试失败：{item.name}")
            logger.error(f"失败原因：{report.longrepr}")
            #添加失败信息
            allure.attach(
                str(report.longrepr),
                name="失败详情",
                attachment_type = allure.attachment_type.TEXT
            )
