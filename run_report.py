from datetime import datetime
from watchlist_loader import load_watchlist
from data_fetcher import get_stock_hist, extract_price_summary
from news_fetcher import get_web_search_news
from report_generator import generate_report
from send_email import send_email


def build_email_html(report_items: list[dict]) -> str:
    sections = []

    for item in report_items:
        section = f"""
        <div style="margin-bottom: 32px; padding: 16px; border: 1px solid #ddd; border-radius: 10px;">
            <h2 style="margin: 0 0 12px 0;">{item['name']}（{item['ts_code']}）</h2>
            <pre style="white-space: pre-wrap; font-family: Arial, sans-serif; line-height: 1.7; margin: 0;">{item['report_text']}</pre>
        </div>
        """
        sections.append(section)

    html = f"""
    <html>
      <body style="font-family: Arial, sans-serif; line-height: 1.6; padding: 24px; color: #222;">
        <h1 style="margin-bottom: 8px;">盘前交易指导简报</h1>
        <p style="color: #666;">生成时间：{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
        {''.join(sections)}
      </body>
    </html>
    """
    return html


def main():
    watchlist = load_watchlist()
    report_items = []

    for stock in watchlist:
        code = stock["code"]
        ts_code = stock.get("ts_code", code)
        name = stock["name"]

        print(f"\n开始处理：{name} {ts_code}")

        # 1. 获取价格数据
        df = get_stock_hist(code, "20260301", "20260327")
        price_summary = extract_price_summary(df)

        # 2. 获取新闻
        news_list = get_web_search_news(ts_code, name)

        # 3. 生成报告
        report_text = generate_report(ts_code, name, price_summary, news_list)

        print("\n===== 报告预览 =====")
        print(report_text)
        print("===================\n")

        report_items.append({
            "name": name,
            "ts_code": ts_code,
            "report_text": report_text
        })

    # 4. 拼接邮件 HTML
    html_content = build_email_html(report_items)

    # 5. 发送邮件
    subject = f"【盘前交易指导简报】{datetime.now().strftime('%Y-%m-%d')}"
    send_email(subject, html_content)

    print("邮件发送完成")


if __name__ == "__main__":
    main()