# 接口自动化测试项目

> 基于 Python + pytest + Requests + YAML + JSON Schema + Allure 的电商接口自动化测试框架

---

## 目录

- [项目简介](#项目简介)
- [技术栈](#技术栈)
- [项目结构](#项目结构)
- [环境搭建](#环境搭建)
- [快速开始](#快速开始)
- [测试命令大全](#测试命令大全)
- [测试用例清单](#测试用例清单)
- [Mock API 说明](#mock-api-说明)
- [框架设计说明](#框架设计说明)
- [日志与报告](#日志与报告)
- [常见问题](#常见问题)
- [许可证](#许可证)

---

## 项目简介

本项目是一套完整的**电商接口自动化测试框架**，用于模拟和测试电商系统中的核心业务流程——登录、订单创建、支付。

### 核心特点

- **数据驱动**：测试数据存储在 YAML 文件中，新增用例无需修改代码
- **结构清晰**：4 层模块化架构（配置层 / 工具层 / 数据层 / 用例层）
- **三重断言**：HTTP 状态码 + 业务消息 + JSON Schema 结构校验
- **Mock 服务器**：内置 Flask Mock API，无需依赖真实后端即可完整运行
- **状态隔离**：每个测试用例前自动重置 Mock 服务器状态，保证用例独立性
- **可视化报告**：集成 Allure 报告，支持分级标注（Feature / Story / Step）
- **完整日志**：双通道日志输出（控制台 + 文件），便于问题定位

### 覆盖范围

| 业务模块 | 接口 | 测试用例数 |
|---------|-----|-----------|
| 用户管理 | POST /api/login | 4 |
| 订单管理 | POST /api/order | 5 |
| 支付管理 | POST /api/payment | 6 |
| **合计** | | **15** |

---

## 技术栈

| 类别 | 技术 | 版本 | 用途 |
|-----|------|------|-----|
| 编程语言 | Python | 3.10+ | — |
| 测试框架 | pytest | 7.4.3 | 测试执行与用例管理 |
| HTTP 请求 | requests | 2.31.0 | 发送接口请求 |
| 数据文件 | PyYAML | 6.0.1 | 解析 YAML 测试数据 |
| 响应校验 | jsonschema | 4.20.0 | JSON Schema 结构校验 |
| 测试报告 | allure-pytest | 2.13.2 | 生成 Allure 报告 |
| 环境变量 | python-dotenv | 1.0.0 | 环境变量管理 |
| Mock 服务 | Flask | 2.x+ | 模拟后端 API |

---

## 项目结构

```
Project_01/
├── config/                     # 配置模块
│   ├── __init__.py            # 模块入口
│   ├── config.yaml            # 主配置文件（URL、日志、邮件）
│   └── settings.py            # 配置读取类（单例模式）
├── utils/                      # 工具模块
│   ├── __init__.py            # 模块入口
│   ├── logger.py              # 日志工具（单例模式、双通道输出）
│   ├── http_client.py         # HTTP 请求客户端（Session 保持登录）
│   ├── schema_validator.py    # JSON Schema 响应校验器
│   └── data_loader.py         # YAML 测试数据加载器
├── data/                       # 测试数据模块
│   ├── login_data.yaml        # 登录接口测试数据（4 用例）
│   ├── order_data.yaml        # 订单接口测试数据（5 用例）
│   └── payment_data.yaml      # 支付接口测试数据（6 用例）
├── testcases/                  # 测试用例模块
│   ├── __init__.py            # 模块入口
│   ├── test_login.py          # 登录接口测试类（TestLogin）
│   ├── test_order.py          # 订单接口测试类（TestOrder）
│   └── test_payment.py        # 支付接口测试类（TestPayment）
├── reports/                    # 测试报告目录
│   ├── allure-results/        # Allure 测试结果数据
│   └── allure-report/         # Allure HTML 报告
├── logs/                       # 日志目录
│   └── test.log               # 测试执行日志
├── conftest.py                # pytest fixture 与钩子函数配置
├── pytest.ini                 # pytest 运行配置
├── mock_server.py             # Flask Mock API 服务器
└── requirements.txt           # 项目依赖清单
```

---

## 环境搭建

### 1. 前置条件

- Python 3.10 或更高版本
- pip（Python 包管理工具）
- Allure Commandline（生成 Allure 报告时需要）

### 2. 创建并激活虚拟环境

```powershell
# Windows PowerShell
cd E:\PythonProject1\Project_01
python -m venv venv
.\venv\Scripts\Activate.ps1
```

```bash
# Linux / Mac
cd /path/to/Project_01
python3 -m venv venv
source venv/bin/activate
```

激活成功后，终端提示符会显示 `(venv)` 前缀。

### 3. 安装项目依赖

```bash
pip install -r requirements.txt
```

`requirements.txt` 内容：

```
pytest==7.4.3
requests==2.31.0
PyYAML==6.0.1
jsonschema==4.20.0
allure-pytest==2.13.2
python-dotenv==1.0.0
Flask>=2.0.0
```

### 4. 安装 Allure Commandline（生成报告需要）

**Windows（推荐使用 Scoop）：**

```powershell
scoop install allure
```

**或手动安装：**

1. 访问 [Maven 仓库](https://repo.maven.apache.org/maven2/io/qameta/allure/allure-commandline/)
2. 下载最新版本的 zip 包（如 `2.24.0`）
3. 解压到任意目录
4. 将解压目录下的 `bin` 路径添加到系统环境变量 `PATH`
5. 新开终端验证：`allure --version`

**验证安装：**

```bash
python --version           # Python 3.10+
pytest --version           # pytest 7.4.3
allure --version           # Allure Commandline
```

---

## 快速开始

### 步骤 1：启动 Mock 服务器

在一个终端窗口中运行：

```powershell
cd E:\PythonProject1\Project_01
.\venv\Scripts\Activate.ps1
python mock_server.py
```

预期输出：

```
Mock服务器启动在 http://localhost:5000
可用接口:
  POST /api/login - 登录
  POST /api/order - 创建订单
  POST /api/payment - 支付
  GET  /api/health - 健康检查
  POST /api/reset - 状态重置
 * Running on http://127.0.0.1:5000
```

### 步骤 2：验证 Mock 服务器（可选）

在另一个终端中：

```powershell
curl http://localhost:5000/api/health
```

预期返回：

```json
{
  "status": "ok"
}
```

### 步骤 3：运行全部测试

```powershell
pytest -v
```

预期输出（节选）：

```
collected 15 items

testcases/test_login.py::TestLogin::test_login[case0] PASSED
testcases/test_login.py::TestLogin::test_login[case1] PASSED
testcases/test_login.py::TestLogin::test_login[case2] PASSED
testcases/test_login.py::TestLogin::test_login[case3] PASSED
testcases/test_order.py::TestOrder::test_create_order[case0] PASSED
...
testcases/test_payment.py::TestPayment::test_payment[case5] PASSED

========== 15 passed in 61.34s ==========
```

### 步骤 4：生成并查看 Allure 报告

```powershell
# 1. 运行测试并生成结果数据
pytest -v --alluredir=reports/allure-results

# 2. 生成 HTML 报告
allure generate reports/allure-results -o reports/allure-report --clean

# 3. 在浏览器中打开报告
allure open reports/allure-report
```

报告将在默认浏览器中打开，展示测试通过率、用例详情、失败堆栈等信息。

---

## 测试命令大全

### 基础命令

| 命令 | 说明 |
|-----|-----|
| `pytest` | 运行所有测试（静默模式） |
| `pytest -v` | 运行所有测试（详细输出） |
| `pytest -s` | 运行所有测试（显示 print 输出） |
| `pytest -v -s` | 运行所有测试（详细 + 显示 print） |
| `pytest --version` | 查看 pytest 版本 |

### 按模块运行

| 命令 | 说明 |
|-----|-----|
| `pytest testcases/test_login.py -v` | 运行登录模块测试 |
| `pytest testcases/test_order.py -v` | 运行订单模块测试 |
| `pytest testcases/test_payment.py -v` | 运行支付模块测试 |
| `pytest testcases/test_login.py testcases/test_order.py -v` | 同时运行登录和订单模块 |

### 按测试类运行

| 命令 | 说明 |
|-----|-----|
| `pytest testcases/test_login.py::TestLogin -v` | 运行登录测试类 |
| `pytest testcases/test_order.py::TestOrder -v` | 运行订单测试类 |
| `pytest testcases/test_payment.py::TestPayment -v` | 运行支付测试类 |

### 按用例名过滤运行

| 命令 | 说明 |
|-----|-----|
| `pytest -v -k "登录成功"` | 只运行包含"登录成功"的用例 |
| `pytest -v -k "登录失败"` | 只运行包含"登录失败"的用例 |
| `pytest -v -k "支付成功"` | 只运行包含"支付成功"的用例 |
| `pytest -v -k "余额不足 or 订单不存在"` | 运行包含"余额不足"或"订单不存在"的用例 |
| `pytest -v -k "成功"` | 运行所有正向用例 |
| `pytest -v -k "失败"` | 运行所有异常用例 |

### 运行指定用例

| 命令 | 说明 |
|-----|-----|
| `pytest "testcases/test_payment.py::TestPayment::test_payment[case0]" -v` | 运行支付模块第 1 个用例 |
| `pytest "testcases/test_login.py::TestLogin::test_login[case0]" -v` | 运行登录模块第 1 个用例 |

### 带 Allure 报告运行

| 命令 | 说明 |
|-----|-----|
| `pytest -v --alluredir=reports/allure-results` | 运行测试并生成结果数据 |
| `pytest testcases/test_login.py -v --alluredir=reports/allure-results` | 运行登录模块并生成报告数据 |
| `allure generate reports/allure-results -o reports/allure-report --clean` | 生成 HTML 报告 |
| `allure open reports/allure-report` | 在浏览器中打开报告 |

### 测试控制

| 命令 | 说明 |
|-----|-----|
| `pytest -v -x` | 遇到第一个失败立即停止 |
| `pytest -v --maxfail=3` | 遇到 3 个失败后停止 |
| `pytest -v --last-failed` | 只运行上次失败的用例 |
| `pytest -v --failed-first` | 优先运行上次失败的用例 |
| `pytest --collect-only` | 只收集测试用例，不执行 |
| `pytest --collect-only -q` | 列出所有测试用例的 ID |

### 日志控制

| 命令 | 说明 |
|-----|-----|
| `pytest -v -o log_cli=true -o log_cli_level=INFO` | 启用控制台日志（INFO 级别） |
| `pytest -v -o log_cli=true -o log_cli_level=DEBUG` | 启用控制台日志（DEBUG 级别） |

### 清理命令

| 命令 | 说明 |
|-----|-----|
| `Remove-Item -Recurse -Force .pytest_cache, __pycache__ -ErrorAction SilentlyContinue` | 清理 pytest 缓存 |
| `Remove-Item -Recurse -Force reports/allure-results -ErrorAction SilentlyContinue` | 清理 Allure 结果 |
| `Remove-Item -Recurse -Force reports/allure-report -ErrorAction SilentlyContinue` | 清理 Allure 报告 |
| `Clear-Content logs/test.log -ErrorAction SilentlyContinue` | 清空日志文件 |

### 一键完整流程（推荐）

```powershell
# 启动 Mock 服务器（终端 1）
python mock_server.py

# 运行测试并生成报告（终端 2）
pytest -v --alluredir=reports/allure-results

# 生成并打开 Allure 报告
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
```

---

## 测试用例清单

### 用户管理 - 登录功能

| 用例 ID | 名称 | 测试场景 | 预期状态码 | 预期消息 |
|--------|-----|---------|-----------|---------|
| case0 | 登录成功-正常用户 | 使用正确的用户名和密码登录 | 200 | 登录成功 |
| case1 | 登录失败-密码错误 | 使用正确用户名但错误密码登录 | 401 | 密码错误 |
| case2 | 登录失败-用户不存在 | 使用不存在的用户名登录 | 404 | 用户不存在 |
| case3 | 登录失败-缺少密码 | 只提供用户名，不提供密码 | 400 | 参数错误 |

### 订单管理 - 订单创建

| 用例 ID | 名称 | 测试场景 | 预期状态码 | 预期消息 |
|--------|-----|---------|-----------|---------|
| case0 | 创建订单成功-正常商品 | 购买正常商品 | 200 | 订单创建成功 |
| case1 | 创建订单成功-批量购买 | 批量购买商品 | 200 | 订单创建成功 |
| case2 | 创建订单失败-数量为0 | 购买数量为 0 | 400 | 数量必须大于0 |
| case3 | 创建订单失败-商品不存在 | 购买不存在的商品 | 404 | 商品不存在 |
| case4 | 创建订单失败-库存不足 | 购买数量超过库存上限 | 400 | 库存不足 |

### 支付管理 - 支付功能

| 用例 ID | 名称 | 测试场景 | 预期状态码 | 预期消息 |
|--------|-----|---------|-----------|---------|
| case0 | 支付成功-微信支付 | 使用微信支付完成订单 | 200 | 支付成功 |
| case1 | 支付成功-支付宝支付 | 使用支付宝完成订单 | 200 | 支付成功 |
| case2 | 支付失败-余额不足 | 账户余额不足以支付订单 | 400 | 余额不足 |
| case3 | 支付失败-订单已支付 | 重复支付已完成的订单 | 400 | 订单已支付 |
| case4 | 支付失败-订单不存在 | 支付不存在的订单 | 404 | 订单不存在 |
| case5 | 支付失败-金额不匹配 | 支付金额与订单金额不符 | 400 | 支付金额不正确 |

**总计：15 个测试用例**

---

## Mock API 说明

### 服务器信息

- **Base URL**：`http://localhost:5000/api`
- **启动方式**：`python mock_server.py`

### 接口列表

#### 1. 登录接口

```
POST /api/login
Content-Type: application/json

{
  "username": "admin",
  "password": "123456"
}
```

**响应示例（成功）：**

```json
{
  "code": 200,
  "message": "登录成功",
  "data": {
    "token": "TKxxxxxx",
    "user_id": 1001
  }
}
```

**响应示例（失败）：**

```json
{
  "code": 401,
  "message": "密码错误",
  "data": null
}
```

**预置用户：**

| 用户名 | 密码 | 用户 ID |
|-------|-----|--------|
| admin | 123456 | 1001 |
| user1 | password | 1002 |

---

#### 2. 创建订单接口

```
POST /api/order
Content-Type: application/json

{
  "product_id": "P001",
  "quantity": 2,
  "user_id": 1001
}
```

**响应示例（成功）：**

```json
{
  "code": 200,
  "message": "订单创建成功",
  "data": {
    "order_id": "ORDxxxxxx",
    "amount": 199.98,
    "status": "pending"
  }
}
```

**预置商品：**

| 商品 ID | 名称 | 单价 | 库存 |
|--------|-----|------|-----|
| P001 | 商品A | 99.99 | 100 |
| P002 | 商品B | 199.99 | 50 |
| P003 | 商品C | 29.99 | 10 |

---

#### 3. 支付接口

```
POST /api/payment
Content-Type: application/json

{
  "order_id": "ORD001",
  "payment_method": "wechat",
  "amount": 199.99
}
```

**响应示例（成功）：**

```json
{
  "code": 200,
  "message": "支付成功",
  "data": {
    "payment_id": "PAYxxxxxx",
    "status": "success",
    "transaction_id": "TXNxxxxxx"
  }
}
```

**预置订单（用于支付测试）：**

| 订单 ID | 金额 | 状态 | 说明 |
|--------|------|-----|------|
| ORD001 | 199.99 | pending | 微信支付测试用 |
| ORD002 | 299.99 | pending | 支付宝支付测试用 |
| ORD003 | 149.95 | paid | 已支付订单测试用 |
| ORD004 | 199.99 | pending | 金额不匹配测试用 |

---

#### 4. 健康检查接口

```
GET /api/health
```

**响应示例：**

```json
{
  "status": "ok"
}
```

---

#### 5. 状态重置接口

```
POST /api/reset
```

**说明**：将所有预置订单恢复到初始状态，用于保证测试用例之间的独立性。`conftest.py` 中定义的 function 级别 fixture 会在每个测试用例执行前自动调用此接口。

**响应示例：**

```json
{
  "code": 200,
  "message": "重置成功",
  "data": null
}
```

---

## 框架设计说明

### 1. 配置模块（config/）

**设计模式：单例模式**

`config/settings.py` 中实现的 `Config` 类使用 `_instance` 类属性配合 `__new__` 方法保证全局只有一个实例。配置文件（`config/config.yaml`）只读取一次，避免重复的文件 IO 操作。

```python
class Config:
    _instance = None
    _config = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
```

### 2. 日志工具（utils/logger.py）

**设计模式：单例模式 + logging 模块封装**

- 使用 `_initialized` 标志防止重复初始化（避免 handler 重复添加）
- 同时输出到**控制台**和**文件**（`logs/test.log`）
- 日志级别从 `config.yaml` 中读取，支持动态调整

### 3. HTTP 请求客户端（utils/http_client.py）

**核心机制：requests.Session**

- `requests.Session` 会保持 TCP 连接（连接池复用）
- 自动保存 cookies 和自定义 headers
- 登录后通过 `set_token` 方法将 `Authorization: Bearer {token}` 添加到 session headers
- 所有后续请求自动带上认证信息

### 4. Schema 校验器（utils/schema_validator.py）

**校验策略：只对成功用例做结构校验**

- 使用 `jsonschema.validate()` 方法校验响应结构
- 校验内容：字段是否存在、类型是否正确、嵌套结构是否完整
- **不校验具体值**，那是 `assert` 的责任
- `validate_schema` 标志在 YAML 中控制是否启用此校验

### 5. 数据驱动（utils/data_loader.py + data/*.yaml）

**核心机制：pytest.parametrize + YAML**

```python
@pytest.mark.parametrize("case", data_loader.load_test_cases('login_data.yaml'))
def test_login(self, case):
    # case 是一个 dict，包含 name, description, request, expected, validate_schema
```

- `DataLoader` 从 YAML 文件中读取 `test_cases` 列表
- pytest 会为列表中的每个元素生成独立的测试用例
- **新增测试用例只需在 YAML 中添加一行数据**，无需改动代码

### 6. pytest fixture（conftest.py）

**fixture 分层设计：**

| scope | fixture | 作用 |
|-------|---------|-----|
| session | setup_session | 打印整个测试会话的开始/结束日志 |
| function | setup_function | 每个用例前调用 `/api/reset` 重置状态，打印用例开始/结束日志 |

**钩子函数：**

`pytest_runtest_makereport` — 在每个测试项完成后自动记录通过/失败状态到日志，并将失败堆栈附加到 Allure 报告中。

### 7. 测试用例执行流程

每个测试用例的执行步骤：

1. **开始日志** — 记录"测试用例开始"
2. **状态重置** — 调用 `POST /api/reset` 重置 Mock 服务器
3. **发送请求** — 通过 `http_client.post()` 发送 POST 请求
4. **断言状态码** — `assert response.status_code == expected_code`
5. **断言业务消息** — `assert response.json()['message'] == expected_message`
6. **Schema 校验**（仅成功用例）— 验证响应结构是否符合接口契约
7. **保存 Token**（仅登录成功）— 将 Token 保存到 session headers 并附加到 Allure 报告
8. **结束日志** — 记录"测试用例结束"

---

## 日志与报告

### 日志输出

测试执行过程中，日志同时输出到两个地方：

1. **控制台** — 实时查看测试进展（`pytest.ini` 中 `log_cli=true`）
2. **日志文件** — `logs/test.log`（配置文件中 `log.file` 指定）

**日志级别：**

- `DEBUG` — 调试信息（请求参数、响应内容等详细数据）
- `INFO` — 正常流程信息（请求发送、断言通过、用例开始/结束）
- `WARNING` — 警告信息
- `ERROR` — 错误信息（测试失败、请求异常）

**日志格式：**

```
%(asctime)s - %(name)s - %(levelname)s - %(message)s
```

示例：

```
2026-06-20 10:30:15,123 - APITest - INFO - 请求: POST http://localhost:5000/api/login
2026-06-20 10:30:15,234 - APITest - INFO - 响应状态码: 200
2026-06-20 10:30:15,245 - APITest - INFO - 消息验证通过: 登录成功
```

### Allure 报告

**报告结构：**

- **Feature**（功能模块）：用户管理、订单管理、支付管理
- **Story**（用户故事）：登录功能、订单创建、支付功能
- **Test Case**（测试用例）：每个 YAML 中定义的用例
- **Step**（测试步骤）：发送请求、状态码验证、消息验证、Schema 校验等
- **Attachment**（附件）：失败用例的堆栈信息、登录 Token

**生成报告的三步：**

```powershell
# 1. 运行测试并收集结果（JSON 文件写入 reports/allure-results）
pytest -v --alluredir=reports/allure-results

# 2. 将结果数据渲染为 HTML 报告
allure generate reports/allure-results -o reports/allure-report --clean

# 3. 打开报告（默认浏览器）
allure open reports/allure-report
```

---

## 常见问题

### Q1: 运行测试时报 `AttributeError: 'NoneType' object has no attribute 'log_config'`

**原因**：config 模块的单例实现有问题，导致 `_config` 没有正确加载。

**解决**：
1. 检查 `config/settings.py` 的 `__new__` 方法是否正确设置了 `cls._instance`
2. 检查 `config/config.yaml` 文件是否存在且格式正确
3. 清理 Python 缓存：`Get-ChildItem -Recurse -Directory __pycache__ | Remove-Item -Recurse -Force`

### Q2: 所有测试都报连接错误 `Connection refused`

**原因**：Mock 服务器未启动。

**解决**：在另一个终端运行 `python mock_server.py`，确认终端显示 `Running on http://127.0.0.1:5000`。

### Q3: 日志重复打印多次

**原因**：Logger 的 handler 被重复添加了。

**解决**：检查 `utils/logger.py` 中是否有 `_initialized` 标志和 `if not self.logger.handlers` 的判断。

### Q4: `支付失败-订单已支付` 用例偶尔失败

**原因**：测试用例执行顺序问题，前面的用例已经把订单状态改成了 paid。

**解决**：项目中已通过 `conftest.py` 的 function fixture 在每个用例前调用 `/api/reset` 来解决。如果仍有问题，检查 Mock 服务器中 `ORD003` 的初始状态是否为 `paid`。

### Q5: 浮点数金额比较精度问题（例如 29.99 × 5 ≠ 149.95）

**原因**：浮点数二进制表示的精度问题。

**解决**：使用 `round(amount, 2)` 保留两位小数后再比较，或设置一个容差值（如 `abs(a - b) < 0.01`）。

### Q6: Allure 报告生成失败

**原因**：未安装 Allure Commandline，或版本不兼容。

**解决**：
1. 确认已安装：`allure --version`
2. 如果未安装，使用 `scoop install allure`（Windows）或其他方式安装
3. 确认 Java 环境已安装（Allure 需要 Java 8+）

### Q7: pytest 找不到测试用例（collected 0 items）

**原因**：pytest 的测试发现规则未匹配到测试文件或类。

**解决**：
1. 确认在项目根目录运行 pytest
2. 确认 `pytest.ini` 存在且配置正确
3. 确认测试文件命名为 `test_*.py`，测试类以 `Test` 开头，测试方法以 `test_` 开头

---

## 许可证

MIT License

---

## 联系方式

如有问题或建议，欢迎提交 Issue 或 PR。

---

*本文档最后更新时间：2026-06-20*
