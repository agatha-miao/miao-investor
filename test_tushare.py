import tushare as ts


ts.set_token("2590cc4960401101e5cbe5c7a068806ba10e17c0bc8f27f3d672fed9")

# 初始化 pro 接口
pro = ts.pro_api()

# 获取交易日历
df = pro.trade_cal(
    exchange='',
    start_date='20260301',
    end_date='20260331',
    fields='exchange,cal_date,is_open,pretrade_date'
)

print(df.head())