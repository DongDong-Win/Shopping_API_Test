import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from config import config
from utils.logger import logger

#邮件通知
class EmailSender:
    def __init__(self):
        self.email_config = config.email_config

    #发送测试报告邮件
    def send_test_report(self,subject,body,is_html=True):
        """
        Args:
            subject:邮件主题
            body:邮件内容
            is_html:是否HTML格式
        """
        try:
            # 创建邮件对象
            message = MIMEMultipart()
            message['From'] = self.email_config['sender']
            message['To'] = self.email_config['receiver']
            message['Subject'] = subject

            # 添加邮件内容
            content_type = 'html' if is_html else 'plain'
            message.attach(MIMEText(body, content_type, 'utf-8'))

            # 连接SMTP服务器并发送
            with smtplib.SMTP_SSL(
                    self.email_config['smtp_server'],
                    self.email_config['smtp_port']
            ) as server:
                server.login(
                    self.email_config['sender'],
                    self.email_config['password']
                )
                server.sendmail(
                    self.email_config['sender'],
                    self.email_config['receiver'],
                    message.as_string()
                )

            logger.info("邮件发送成功")
            return True

        except Exception as e:
            logger.error(f"邮件发送失败: {str(e)}")
            return False


    #生成测试报告邮件内容
    def generate_report_email(self,test_results):
        """
        Args:
            test_results:测试结果字典（passed,failed,total）
        Returns:
            HTML格式的邮件内容
        """
        passed = test_results.get('passed', 0)
        failed = test_results.get('failed', 0)
        total = test_results.get('total', 0)
        duration = test_results.get('duration', 0)

        # 根据结果设置颜色
        if failed == 0:
            status_color = "#28a745"  # 绿色
            status_text = "✅ 全部通过"
        else:
            status_color = "#dc3545"  # 红色
            status_text = "❌ 存在失败"

        html = f"""
                <!DOCTYPE html>
                <html>
                <head>
                    <meta charset="utf-8">
                    <style>
                        body {{ font-family: Arial, sans-serif; padding: 20px; }}
                        .header {{ background-color: #f8f9fa; padding: 20px; border-radius: 5px; }}
                        .status {{ font-size: 24px; font-weight: bold; color: {status_color}; }}
                        .stats {{ margin-top: 20px; }}
                        .stat-item {{ display: inline-block; margin-right: 30px; }}
                        .stat-value {{ font-size: 32px; font-weight: bold; }}
                        .stat-label {{ color: #6c757d; }}
                    </style>
                </head>
                <body>
                    <div class="header">
                        <h1>接口自动化测试报告</h1>
                        <p class="status">{status_text}</p>
                    </div>

                    <div class="stats">
                        <div class="stat-item">
                            <div class="stat-value">{total}</div>
                            <div class="stat-label">总用例数</div>
                        </div>
                        <div class="stat-item">
                            <div class="stat-value" style="color: #28a745;">{passed}</div>
                            <div class="stat-label">通过</div>
                        </div>
                        <div class="stat-item">
                            <div class="stat-value" style="color: #dc3545;">{failed}</div>
                            <div class="stat-label">失败</div>
                        </div>
                        <div class="stat-item">
                            <div class="stat-value">{duration:.2f}s</div>
                            <div class="stat-label">执行时长</div>
                        </div>
                    </div>

                    <hr>
                    <p>详细报告请查看Allure报告</p>
                </body>
                </html>
                """

        return html




# 全局邮件发送器
email_sender = EmailSender()