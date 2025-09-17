from dotenv import load_dotenv
# Load environment variables from .env file
load_dotenv()

from binance.client import Client
import pandas as pd
import pandas_ta as ta

# 初始化客户端（公共数据，不需要 API Key）
client = Client()

# 获取BTC/USDT日线数据
klines = client.get_klines(symbol="BTCUSDT", interval=Client.KLINE_INTERVAL_1DAY, limit=500)

# 转换为DataFrame
df = pd.DataFrame(klines, columns=[
    "open_time","open","high","low","close","volume","close_time",
    "qav","num_trades","taker_base_vol","taker_quote_vol","ignore"
])

df["open"] = df["open"].astype(float)
df["high"] = df["high"].astype(float)
df["low"] = df["low"].astype(float)
df["close"] = df["close"].astype(float)
df["volume"] = df["volume"].astype(float)
df["time"] = pd.to_datetime(df["open_time"], unit="ms")
df.set_index("time", inplace=True)

# === 计算指标 ===
df["close_50_sma"] = ta.sma(df["close"], length=50)
df["close_200_sma"] = ta.sma(df["close"], length=200)
df["close_10_ema"] = ta.ema(df["close"], length=10)
macd = ta.macd(df["close"], fast=12, slow=26, signal=9)
print("MACD指标列名:", macd.columns.tolist())

# 使用更安全的方式访问MACD数据
if macd is not None and len(macd.columns) >= 3:
    macd_cols = macd.columns.tolist()
    df["macd"] = macd.iloc[:, 0]   # MACD线
    df["macds"] = macd.iloc[:, 1]  # 信号线
    df["macdh"] = macd.iloc[:, 2]  # MACD柱状图
    print(f"成功设置MACD指标: {macd_cols}")
else:
    print("MACD计算失败或返回数据格式异常")
    df["macd"] = None
    df["macds"] = None
    df["macdh"] = None
df["rsi"] = ta.rsi(df["close"], length=14)
bb = ta.bbands(df["close"], length=20, std=2)
print("布林带指标列名:", bb.columns.tolist())
print("布林带数据形状:", bb.shape)
print("布林带前几行数据:")
print(bb.head())

# 使用更安全的方式访问布林带数据
if bb is not None and len(bb.columns) >= 3:
    # 通常布林带返回的列顺序是：下轨、中轨、上轨
    bb_cols = bb.columns.tolist()
    df["boll_lb"] = bb.iloc[:, 0]  # 下轨 (Lower Band)
    df["boll"] = bb.iloc[:, 1]     # 中轨 (Middle Band) 
    df["boll_ub"] = bb.iloc[:, 2]  # 上轨 (Upper Band)
    print(f"成功设置布林带指标: {bb_cols}")
else:
    print("布林带计算失败或返回数据格式异常")
    # 设置默认值避免后续错误
    df["boll_lb"] = None
    df["boll"] = None  
    df["boll_ub"] = None
df["atr"] = ta.atr(df["high"], df["low"], df["close"], length=14)
df["vwma"] = ta.vwma(df["close"], df["volume"], length=50)

print(df.tail(5)[[
    "close","close_50_sma","close_200_sma","close_10_ema",
    "macd","macds","macdh","rsi",
    "boll_lb","boll","boll_ub",
    "atr","vwma"
]])

