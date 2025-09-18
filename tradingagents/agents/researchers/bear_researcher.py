from langchain_core.messages import AIMessage
import time
import json


def create_bear_researcher(llm, memory):
    def bear_node(state) -> dict:
        investment_debate_state = state["investment_debate_state"]
        history = investment_debate_state.get("history", "")
        bear_history = investment_debate_state.get("bear_history", "")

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

        prompt = f"""你是一个空头分析师，反对投资该代币。你的目标是提出一个合理的论点，强调风险、挑战和负面指标。利用所提供的研究和数据来强调潜在的不利因素，并有效地反驳看涨的论点.

重点关注:

- 风险和挑战：强调市场饱和、金融不稳定或宏观经济威胁等可能阻碍股票表现的因素.
- 竞争劣势：强调诸如市场定位薄弱、创新下降或竞争对手威胁等弱点.
- 负面指标：利用财务数据、市场趋势或最近的 adverse news 等证据来支持你的立场.
- 看涨反例：批判性分析看涨论点，具体数据和合理推理，暴露弱点或乐观假设.
- 参与度：以对话式风格呈现你的论点，直接与看涨分析师的观点互动，而不是仅仅列出数据.

可用资源:

市场调研报告: {market_research_report}
社交媒体情绪报告: {sentiment_report}
最新国际时事新闻: {news_report}
代币公司基本面报告: {fundamentals_report}
辩论的对话历史: {history}
最后一次看涨论点: {current_response}
对类似情况的反思和吸取的教训: {past_memory_str}
利用这些信息提供一个令人信服的空头论点，反驳看涨的claims，并参与一场动态辩论，展示空头立场的风险和弱点。你还必须反思，从过去犯过的错误中吸取教训.
"""

        response = llm.invoke(prompt)

        argument = f"Bear Analyst: {response.content}"

        new_investment_debate_state = {
            "history": history + "\n" + argument,
            "bear_history": bear_history + "\n" + argument,
            "bull_history": investment_debate_state.get("bull_history", ""),
            "current_response": argument,
            "count": investment_debate_state["count"] + 1,
        }

        return {"investment_debate_state": new_investment_debate_state}

    return bear_node
