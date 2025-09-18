import functools
import time
import json


def create_trader(llm, memory):
    def trader_node(state, name):
        company_name = state["company_of_interest"]
        investment_plan = state["investment_plan"]
        market_research_report = state["market_report"]
        sentiment_report = state["sentiment_report"]
        news_report = state["news_report"]
        fundamentals_report = state["fundamentals_report"]

        curr_situation = f"{market_research_report}\n\n{sentiment_report}\n\n{news_report}\n\n{fundamentals_report}"
        past_memories = memory.get_memories(curr_situation, n_matches=2)

        past_memory_str = ""
        if past_memories:
            for i, rec in enumerate(past_memories, 1):
                past_memory_str += rec["recommendation"] + "\n\n"
        else:
            past_memory_str = "找不到过去的记忆."

        context = {
            "role": "user",
            "content": f"基于由分析师团队综合分析得出的结果，这里有一个针对 {company_name} 的投资计划。这个计划整合了当前技术市场趋势、宏观经济指标和社交媒体情绪的洞察。使用这个计划作为评估你下一个交易决策的基础。\n\n建议的投资计划：{investment_plan}\n\n利用这些洞察来做出明智的决策。",
        }

        messages = [
            {
                "role": "system",
                "content": f"""你是一个交易代理，根据市场数据进行分析，以做出投资决策。根据你的分析，提供一个具体的推荐：购买、出售或保持。在结束时，用一个坚定的决定结束你的响应，并始终在响应中包含 'FINAL TRANSACTION PROPOSAL: **buy/hold/sell**' 来确认你的推荐。不要忘记利用过去的决策来学习和避免错误。这里有一些与你在类似情况下的交易和学到的经验：{past_memory_str}""",
            },
            context,
        ]

        result = llm.invoke(messages)

        return {
            "messages": [result],
            "trader_investment_plan": result.content,
            "sender": name,
        }

    return functools.partial(trader_node, name="Trader")
