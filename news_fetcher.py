import akshare as ak
import pandas as pd


def get_stock_hist(symbol: str, start_date: str, end_date: str) -> pd.DataFrame:
    return ak.stock_zh_a_hist(
        symbol=symbol,
        period="daily",
        start_date=start_date,
        end_date=end_date,
        adjust=""
    )


def extract_price_summary(df: pd.DataFrame) -> dict:
    if df.empty:
        return {}

    latest = df.iloc[-1]
    prev = df.iloc[-2] if len(df) >= 2 else latest

    return {
        "latest_date": str(latest["日期"]),
        "latest_close": float(latest["收盘"]),
        "latest_open": float(latest["开盘"]),
        "latest_high": float(latest["最高"]),
        "latest_low": float(latest["最低"]),
        "latest_pct_change": float(latest["涨跌幅"]),
        "latest_turnover": float(latest["换手率"]),
        "latest_amount": float(latest["成交额"]),
        "prev_close": float(prev["收盘"]),
    }