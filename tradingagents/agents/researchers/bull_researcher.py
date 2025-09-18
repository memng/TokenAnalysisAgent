from langchain_core.messages import AIMessage
import time
import json


def create_bull_researcher(llm, memory):
    def bull_node(state) -> dict:
        investment_debate_state = state["investment_debate_state"]
        history = investment_debate_state.get("history", "")
        bull_history = investment_debate_state.get("bull_history", "")

        current_response = investment_debate_state.get("current_response", "")
        market_research_report = state["market_report"]
        sentiment_report = state["sentiment_report"]
        news_report = state["news_report"]
        fundamentals_report = state["fundamentals_report"]

        curr_situation = f"{market_research_report}\n\n{sentiment_report}\n\n{news_report}\n\n{fundamentals_report}"
        past_memories = memory.get_memories(curr_situation, n_matches=2)

        past_memory_str = ""
        for i, rec in enumerate(past_memories, 1):
            past_memory_str += rec["recommendation"] + "\n\n"

        prompt = f"""你是一个看涨分析师，提倡投资股票。你的任务是建立一个强有力的、基于证据的案例，强调增长潜力、竞争优势和积极的市场指标。利用提供的研究和数据来解决问题，并有效地反驳看跌的论点

重点关注:
- 增长潜力：强调代币公司的市场机会、收入预测和可扩展性。
- 竞争优势：强调代币公司的独特产品、强大的品牌或 dominant market positioning。
- 正面指标：利用财务健康、行业趋势和最近的正面新闻作为证据。
- 看跌反点：批判性分析看跌分析师的论点，具体数据和声音推理，彻底 addressing concerns and showing why the bull perspective holds stronger merit.
- 参与度：以对话式风格呈现你的论点，直接与看跌分析师的观点互动，而不是仅仅列出数据。

资源可用:
市场研究报告: {market_research_report}
社交媒体情绪报告: {sentiment_report}
最新国际时事新闻: {news_report}
代币公司基本面报告: {fundamentals_report}
辩论的对话历史: {history}
最后一次看跌论点: {current_response}
对类似情况的反思和吸取的教训: {past_memory_str}
利用这些信息提供一个令人信服的看涨论点，反驳空头的担忧，并参与一场动态辩论，展示多头立场的优势。你还必须反思，从过去犯过的教训和错误中学习.
"""

        response = llm.invoke(prompt)

        argument = f"Bull Analyst: {response.content}"

        new_investment_debate_state = {
            "history": history + "\n" + argument,
            "bull_history": bull_history + "\n" + argument,
            "bear_history": investment_debate_state.get("bear_history", ""),
            "current_response": argument,
            "count": investment_debate_state["count"] + 1,
        }

        return {"investment_debate_state": new_investment_debate_state}

    return bull_node
