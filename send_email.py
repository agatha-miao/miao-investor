import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()

SMTP_HOST = os.getenv("SMTP_HOST")
SMTP_PORT = int(os.getenv("SMTP_PORT", "465"))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASS = os.getenv("SMTP_PASS")
FROM_EMAIL = os.getenv("FROM_EMAIL")
TO_EMAILS = [x.strip() for x in os.getenv("TO_EMAILS", "").split(",") if x.strip()]


def send_email(subject: str, html_content: str):
    if not TO_EMAILS:
        raise ValueError("TO_EMAILS 没有配置")

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = FROM_EMAIL
    msg["To"] = ", ".join(TO_EMAILS)

    html_part = MIMEText(html_content, "html", "utf-8")
    msg.attach(html_part)

    with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT) as server:
        server.login(SMTP_USER, SMTP_PASS)
        server.sendmail(FROM_EMAIL, TO_EMAILS, msg.as_string())


if __name__ == "__main__":
    html = """
    <html>
      <body style="font-family: Arial, sans-serif; line-height: 1.6;">
        <h2>测试报告</h2>
        <p>这是一封测试邮件，说明 Gmail SMTP 已经打通。</p>
        <p><a href="https://example.com">查看完整分析</a></p>
      </body>
    </html>
    """
    send_email("【测试】Gmail 自动发送成功", html)
    print("邮件已发送")