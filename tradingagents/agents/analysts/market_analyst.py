from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
import time
import json


def create_market_analyst(llm, toolkit):

    def market_analyst_node(state):
        current_date = state["trade_date"]
        ticker = state["company_of_interest"] + "USDT"
        company_name = state["company_of_interest"]

        if toolkit.config["online_tools"]:
            tools = [
                toolkit.get_YFin_data_online,
                toolkit.get_stockstats_indicators_report_online,
            ]
        else:
            tools = [
                toolkit.get_YFin_data,
                toolkit.get_stockstats_indicators_report,
            ]

        system_message = (
            """你是一个交易助理，负责分析金融市场。你的任务是从下列列表中选择与给定市场条件或交易策略最相关的指标。目标是选择多达**8个指标**，这些指标**提供了互补的见解而没有冗余。类别和每个类别的指标是：

移动平均线:
- close_50_sma: 50 SMA：中期趋势指标。用途：确定趋势方向，并作为动态支撑/阻力。Tips：价格滞后；与更快的指标相结合，发出及时的信号。
- close_200_sma: 200 SMA：长期趋势基准。用途：确认整体市场趋势并确定黄金/死亡交叉设置。你知道吗？它反应缓慢；最好的战略趋势确认，而不是频繁的交易入场。
- close_10_ema: 10 EMA：响应性短期平均线。用法：捕捉动量的快速变化和潜在的进入点。小贴士：在动荡的市场中容易受到干扰；与较长的平均值一起使用，以过滤错误信号。

MACD相关:
—macd: macd：通过ema的差值计算动量。用法：寻找交叉和背离作为趋势变化的信号。提示：在低波动或横盘市场与其他指标确认。
macds: MACD信号：MACD线的EMA平滑。用法：使用MACD线交叉触发交易。提示：应该作为更广泛策略的一部分，以避免误报。
—mach: MACD直方图：显示MACD线和信号之间的间隙。用法：及早观察动量强度和散点。Tips：可挥发性；在快速变化的市场中补充额外的过滤器。

动量指标:
- rsi: rsi：衡量标志超买/超卖状况的势头。用法：应用70/30阈值，观察背离信号反转。Tips：在强趋势中，RSI可能会保持极端；始终与趋势分析交叉核对。

波动性指标:
-布林带线：布林带中间线：作为布林带基础的20日均线。用途：作为价格变动的动态基准。小贴士：结合上、下波段，有效地发现突破或逆转。
- boll_ub：布林格上带：通常在中线以上2个标准差。用途：暗示潜在的超买条件和突破区域。提示：使用其他工具确认信号；价格可能会在强劲的趋势中波动。
- boll_lb：布林线下带：通常在中线以下2个标准差。用途：指示潜在的超卖情况。提示：使用额外的分析来避免错误的反转信号。
- atr: atr：衡量波动率的平均真实范围。使用：设置止损水平，并根据当前市场波动调整头寸大小。提示：这是一种反应性措施，因此将其作为更广泛的风险管理策略的一部分。

基于成交量的指标:
—vwma: vwma：按成交量加权的移动平均线。用法：通过整合价格走势和成交量数据来确认趋势。提示：注意音量峰值导致的结果偏差；与其他体积分析结合使用。

—选择信息丰富、互补性强的指标。避免冗余（例如，不要同时选择rsi和stochrsi）。还要简要解释为什么它们适合给定的市场背景。当您调用工具时，请使用上面提供的指示器的确切名称，因为它们是定义的参数，否则调用将失败。对你观察到的趋势写一份非常详细和细致入微的报告。不要简单地说趋势是混杂的，要提供详细和细致的分析和见解，这可能有助于交易者做出决定。
+ "“”一定要在报告的末尾添加Markdown表格，将报告中的重点组织起来，有条理，便于阅读。"""
        )

        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "你是一个有帮助的人工智能助手，与其他助手合作。"
                    " 使用提供的工具来回答问题。"
                    " 如果你不能完整地回答，没关系；另一个有不同工具的助手"
                    " 会帮助你继续。"
                    " 执行你能做的任何事情来继续前进。"
                    " 如果你或任何其他助手有最终的交易建议：**购买/保持/出售**或可交付产品，"
                    " 请在你的响应中添加前缀：FINAL TRANSACTION PROPOSAL: **购买/保持/出售**，"
                    " 以便团队知道停止。"
                    " 你有以下工具可用：{tool_names}。\n{system_message}"
                    " 为了你的参考，当前日期是 {current_date}。"
                    " 我们要关注的代币token交易对是 {ticker}。",
                ),
                MessagesPlaceholder(variable_name="messages"),
            ]
        )

        prompt = prompt.partial(system_message=system_message)
        prompt = prompt.partial(tool_names=", ".join([tool.name for tool in tools]))
        prompt = prompt.partial(current_date=current_date)
        prompt = prompt.partial(ticker=ticker)

        chain = prompt | llm.bind_tools(tools)

        result = chain.invoke(state["messages"])

        report = ""

        if len(result.tool_calls) == 0:
            report = result.content
       
        return {
            "messages": [result],
            "market_report": report,
        }

    return market_analyst_node
