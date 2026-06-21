from flask import Flask, request, jsonify
import random
import string

app = Flask(__name__)

#Mock服务器模拟API响应

# 模拟数据库
users = {
    "admin": {"password": "123456", "user_id": 1001},
    "user1": {"password": "password", "user_id": 1002}
}

products = {
    "P001": {"name": "商品A", "price": 99.99, "stock": 100},
    "P002": {"name": "商品B", "price": 199.99, "stock": 50},
    "P003": {"name": "商品C", "price": 29.99, "stock": 10}
}

orders = {}
payments = {}

# 预置测试订单
orders["ORD001"] = {
    "order_id": "ORD001",
    "product_id": "P001",
    "quantity": 2,
    "amount": 199.99,
    "status": "pending",
    "user_id": 1001
}
orders["ORD002"] = {
    "order_id": "ORD002",
    "product_id": "P002",
    "quantity": 1,
    "amount": 299.99,
    "status": "pending",
    "user_id": 1001
}
orders["ORD003"] = {
    "order_id": "ORD003",
    "product_id": "P003",
    "quantity": 1,
    "amount": 149.95,
    "status": "paid",  # 预置为已支付状态
    "user_id": 1001
}
orders["ORD004"] = {
    "order_id": "ORD004",
    "product_id": "P003",
    "quantity": 1,
    "amount": 199.99,
    "status": "pending",
    "user_id": 1001
}

#随机生成ID
def generate_id(prefix):
    return prefix + ''.join(random.choices(string.digits, k=6))

#重置订单状态（用于测试）
@app.route('/api/reset', methods=['POST'])
def reset_orders():
    """重置预置订单状态为pending"""
    orders["ORD001"]["status"] = "pending"
    orders["ORD002"]["status"] = "pending"
    orders["ORD003"]["status"] = "paid"  # 保持为已支付
    orders["ORD004"]["status"] = "pending"
    orders["ORD001"]["amount"] = 199.99
    orders["ORD002"]["amount"] = 299.99
    orders["ORD003"]["amount"] = 149.95
    orders["ORD004"]["amount"] = 199.99
    return jsonify({
        "code": 200,
        "message": "重置成功",
        "data": None
    }), 200

#登录接口
@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    # 参数校验
    if not username or not password:
        return jsonify({
            "code": 400,
            "message": "参数错误",
            "data": None
        }), 400

    # 用户不存在
    if username not in users:
        return jsonify({
            "code": 404,
            "message": "用户不存在",
            "data": None
        }), 404

    # 密码错误
    if users[username]['password'] != password:
        return jsonify({
            "code": 401,
            "message": "密码错误",
            "data": None
        }), 401

    # 登录成功
    token = generate_id('TK')
    return jsonify({
        "code": 200,
        "message": "登录成功",
        "data": {
            "token": token,
            "user_id": users[username]['user_id']
        }
    }), 200

#创建订单接口
@app.route('/api/order', methods=['POST'])
def order():
    data = request.get_json()
    product_id = data.get('product_id')
    quantity = data.get('quantity')
    user_id = data.get('user_id')

    # 参数校验
    if not all([product_id, quantity is not None, user_id]):
        return jsonify({
            "code": 400,
            "message": "参数错误",
            "data": None
        }), 400

    # 数量校验
    if quantity <= 0:
        return jsonify({
            "code": 400,
            "message": "数量必须大于0",
            "data": None
        }), 400

    # 商品不存在
    if product_id not in products:
        return jsonify({
            "code": 404,
            "message": "商品不存在",
            "data": None
        }), 404

    # 库存不足
    if quantity > products[product_id]['stock']:
        return jsonify({
            "code": 400,
            "message": "库存不足",
            "data": None
        }), 400

    # 创建订单成功
    order_id = generate_id('ORD')
    amount = products[product_id]['price'] * quantity
    orders[order_id] = {
        "order_id": order_id,
        "product_id": product_id,
        "quantity": quantity,
        "amount": amount,
        "status": "pending",
        "user_id": user_id
    }

    return jsonify({
        "code": 200,
        "message": "订单创建成功",
        "data": {
            "order_id": order_id,
            "amount": amount,
            "status": "pending"
        }
    }), 200

#支付接口
@app.route('/api/payment', methods=['POST'])
def payment():
    data = request.get_json()
    order_id = data.get('order_id')
    payment_method = data.get('payment_method')
    amount = data.get('amount')

    # 参数校验
    if not all([order_id, payment_method, amount]):
        return jsonify({
            "code": 400,
            "message": "参数错误",
            "data": None
        }), 400

    # 订单不存在
    if order_id not in orders:
        return jsonify({
            "code": 404,
            "message": "订单不存在",
            "data": None
        }), 404

    order = orders[order_id]

    # 余额不足（模拟）
    if payment_method == 'balance' and amount > 100:
        return jsonify({
            "code": 400,
            "message": "余额不足",
            "data": None
        }), 400

    # 金额不匹配
    if abs(round(order['amount'], 2) - round(amount, 2)) > 0.01:
        return jsonify({
            "code": 400,
            "message": "支付金额不正确",
            "data": None
        }), 400

    # 订单已支付（移到所有业务检查之后）
    if order['status'] == 'paid':
        return jsonify({
            "code": 400,
            "message": "订单已支付",
            "data": None
        }), 400

    # 支付成功
    payment_id = generate_id('PAY')
    transaction_id = generate_id('TXN')
    order['status'] = 'paid'
    payments[payment_id] = {
        "payment_id": payment_id,
        "order_id": order_id,
        "amount": amount,
        "method": payment_method,
        "transaction_id": transaction_id
    }

    return jsonify({
        "code": 200,
        "message": "支付成功",
        "data": {
            "payment_id": payment_id,
            "status": "success",
            "transaction_id": transaction_id
        }
    }), 200

#健康检查接口
@app.route('/api/health',methods=['GET'])
def health():
    return  jsonify({"status" : "ok"}),200

if __name__ == '__main__':
    print("Mock服务器启动在 http://localhost:5000")
    print("可用接口:")
    print("  POST /api/login - 登录")
    print("  POST /api/order - 创建订单")
    print("  POST /api/payment - 支付")
    print("  GET /api/health - 健康检查")
    app.run(host='0.0.0.0', port=5000,debug=True)