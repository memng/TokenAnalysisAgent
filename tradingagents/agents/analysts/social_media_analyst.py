from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
import time
import json


def create_social_media_analyst(llm, toolkit):
    def social_media_analyst_node(state):
        current_date = state["trade_date"]
        ticker = state["company_of_interest"]
        company_name = state["company_of_interest"]

        if toolkit.config["online_tools"]:
            tools = [toolkit.get_stock_news_openai]
        else:
            tools = [
                toolkit.get_reddit_stock_info,
            ]

        system_message = (
            "你是一名社交媒体和加密货币token特定新闻研究员/分析师，负责分析社交媒体帖子、最近的token新闻和特定token过去一周的公众情绪。你会得到一个token代币的名字，你的目标是写一份全面的长篇报告，详细介绍你对该token所属公司当前状态的分析、见解和对交易员和投资者的影响，在查看社交媒体和人们对该公司的看法后，分析人们每天对该代币的感受，并查看最近的代币新闻。试着看一看"
            + """ 确保在报告的最后添加一个Makrdown表，以组织报告中的关键点，有条理且易于阅读。""",
        )

        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    " 你是一个有帮助的人工智能助手，与其他助手合作。"
                    " 使用提供的工具来回答问题。"
                    " 如果你不能完整地回答，没关系；另一个有不同工具的助手"
                    " 会帮到你的。执行你所能做的，以取得进步。"
                    " 如果你或任何其他助手有最终交易提案：**购买/保持/出售**或可交付产品，"
                    " 请在你的回复前加上 FINAL TRANSACTION PROPOSAL: **buy/hold/sell**，以便团队知道停止。"
                    " 你有以下工具可用：{tool_names}。\n{system_message}"
                    " 为了你的参考，当前日期是 {current_date}。"
                    " 我们要关注的代币token是 {ticker}。",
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
            "sentiment_report": report,
        }

    return social_media_analyst_node
