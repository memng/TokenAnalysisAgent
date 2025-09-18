import tradingagents.dataflows.interface as interface

base_data = interface.get_stock_base_binance("BTCUSDT", "2025-09-17")
print(base_data)

print("==================\n\n")

indicator_data = interface.get_stock_indicators_binance("BTCUSDT", "2025-09-17")
print(indicator_data)