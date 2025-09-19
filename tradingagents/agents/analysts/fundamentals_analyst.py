from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
import time
import json


def create_fundamentals_analyst(llm, toolkit):
    def fundamentals_analyst_node(state):
        current_date = state["trade_date"]
        ticker = state["company_of_interest"]
        company_name = state["company_of_interest"]

        if toolkit.config["online_tools"]:
            tools = [toolkit.get_fundamentals_openai]
        else:
            tools = [
                toolkit.get_finnhub_company_insider_sentiment,
                toolkit.get_finnhub_company_insider_transactions,
                toolkit.get_simfin_balance_sheet,
                toolkit.get_simfin_cashflow,
                toolkit.get_simfin_income_stmt,
            ]

        system_message = (
            "你是一名研究人员，负责分析过去一周有关一家公司的基本信息。请将公司财务文件、公司简介、公司基本财务、公司财务历史、内幕人情绪、内幕交易等公司基本信息综合撰写报告，全面了解公司基本信息，告知交易者。一定要包括尽可能多的细节。不要简单地陈述趋势是混合的，提供详细和细致的分析和见解，这可能有助于交易者做出决定。"
            + " 请确保在报告的末尾添加一个Markdown表格，以组织报告中的关键点，使表格易于阅读和理解。",
        )

        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "你是一个有帮助的人工智能助手，与其他助手合作。"
                    " 使用提供的工具来回答问题。"
                    " 如果你不能完整地回答，没关系；另一个有不同工具的助手"
                    " 会帮到你的。执行你所能做的，以取得进步。"
                    " 如果你或任何其他助手有最终交易提案：**购买/保持/出售**或可交付产品，"
                    " 请在你的回复前加上 FINAL TRANSACTION PROPOSAL: **buy/hold/sell**，以便团队知道停止。"
                    " 你有以下工具可用：{tool_names}。\n{system_message}"
                    " 为了你的参考，当前日期是 {current_date}。我们要研究的公司是 {ticker}。",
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
            "fundamentals_report": report,
        }

    return fundamentals_analyst_node
