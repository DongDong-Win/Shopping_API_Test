import requests
from utils.logger import logger
from config import config

#http请求封装

class HTTPClient:
    def __init__(self):
        #保持会话状态
        self.session = requests.Session()
        self.base_url = config.base_url
        #设置默认请求头
        self.session.headers.update({
            'Content-Type' : 'application/json',
            'Accept' : 'application/json',
        })

    def request(self,method,endpoint,**kwargs):
        url = f"{self.base_url}{endpoint}"

        #请求信息记录
        logger.info(f"请求：{method}{url}")
        logger.debug(f"请求参数：{kwargs}")

        try:
            response = self.session.request(method,url,**kwargs)
            #记录响应信息
            logger.info(f"响应状态码：{response.status_code}")
            logger.info(f"响应内容：{response.text}")
            return response

        except requests.RequestException as e:
            logger.error(f"请求异常：{str(e)}")
            raise

    def get(self,endpoint,**kwargs):
        return self.request('GET',endpoint,**kwargs)
    def post(self,endpoint,**kwargs):
        return self.request('POST',endpoint,**kwargs)
    def put(self,endpoint,**kwargs):
        return self.request('PUT',endpoint,**kwargs)
    def delete(self,endpoint,**kwargs):
        return self.request('DELETE',endpoint,**kwargs)

    def set_token(self,token):
        #设置token
        self.session.headers.update({
            'Authorization' : f'Bearer {token}'
        })
        logger.info("已设置认证Token")

#全局HTTP客户端实例
http_client = HTTPClient()