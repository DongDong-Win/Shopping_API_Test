import jsonschema
from utils.logger import logger

#JSON Schema校验器
class SchemaValidator:

    # 校验响应数据是否符合schema定义
    @staticmethod
    def validate(response_data,schema):

        """
        Args:
            response_data: 实际响应数据（字典）
            schema: JSON Schema定义

        Returns:
            bool: 校验是否通过

        Raises:
            jsonschema.ValidationError: 校验失败时抛出
        """
        try:
            jsonschema.validate(instance=response_data, schema=schema)
            logger.info("Schema校验通过")
            return True
        except jsonschema.ValidationError as e:
            logger.error(f"Schema校验失败:{e.message}")
            logger.error(f"失败路径：{list(e.absolute_path)}")
            raise

    #校验登录接口响应
    @staticmethod
    def validate_login_response(data):
        schema = {
            "type": "object",
            "required":["code","message","data"],
            "properties": {
                "code":{"type": "integer"},
                "message":{"type": "string"},
                "data":{
                    "type": "object",
                    "required":["token","user_id"],
                    "properties":{
                        "token":{"type": "string"},
                        "user_id":{"type": "integer"},
                    }
                }
            }
        }
        return SchemaValidator.validate(data, schema)

    #校验订单接口响应
    @staticmethod
    def validate_order_response(data):
        schema = {
            "type": "object",
            "required":["code","message","data"],
            "properties": {
                "code":{"type": "integer"},
                "message":{"type": "string"},
                "data":{
                    "type": "object",
                    "required":["order_id","amount","status"],
                    "properties":{
                        "order_id":{"type": "string"},
                        "amount":{"type": "number"},
                        "status":{"type": "string"},
                    }
                }
            }
        }
        return SchemaValidator.validate(data, schema)

    #校验支付接口响应
    @staticmethod
    def validate_payment_response(data):
        schema = {
            "type": "object",
            "required":["code","message","data"],
            "properties": {
                "code":{"type": "integer"},
                "message":{"type": "string"},
                "data":{
                    "type": "object",
                    "required":["payment_id","status"],
                    "properties":{
                        "payment_id":{"type": "string"},
                        "status":{"type": "string"},
                        "transaction_id":{"type": "string"},
                    }
                }
            }
        }
        return SchemaValidator.validate(data, schema)

#全局校验器实例
validator = SchemaValidator()
