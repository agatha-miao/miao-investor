import akshare as ak

df = ak.stock_zh_a_hist(
    symbol="301526",
    period="daily",
    start_date="20260301",
    end_date="20260327",
    adjust=""
)

print(df.head())