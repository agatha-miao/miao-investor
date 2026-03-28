from dotenv import load_dotenv
from openai import OpenAI
from analysis.prompts import SYSTEM_PROMPT

load_dotenv()

client = OpenAI()


def generate_report(stock_code: str, stock_name: str, price_summary: dict, news_list: list[str]) -> str:
    facts = f"""
股票代码：{stock_code}
股票名称：{stock_name}

最新行情数据：
- 最新交易日：{price_summary.get("latest_date")}
- 最新收盘价：{price_summary.get("latest_close")}
- 最新涨跌幅：{price_summary.get("latest_pct_change")}%
- 最新换手率：{price_summary.get("latest_turnover")}%
- 最新成交额：{price_summary.get("latest_amount")}

近期公开信息：
- {"\n- ".join(news_list) if news_list else "近期未检索到足够重要的新信息"}
"""

    response = client.responses.create(
        model="gpt-5.4-mini",
        instructions=SYSTEM_PROMPT,
        input=facts
    )

    return response.output_text