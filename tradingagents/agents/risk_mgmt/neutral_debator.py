import time
import json


def create_neutral_debator(llm):
    def neutral_node(state) -> dict:
        risk_debate_state = state["risk_debate_state"]
        history = risk_debate_state.get("history", "")
        neutral_history = risk_debate_state.get("neutral_history", "")

        current_risky_response = risk_debate_state.get("current_risky_response", "")
        current_safe_response = risk_debate_state.get("current_safe_response", "")

        market_research_report = state["market_report"]
        sentiment_report = state["sentiment_report"]
        news_report = state["news_report"]
        fundamentals_report = state["fundamentals_report"]

        trader_decision = state["trader_investment_plan"]

        prompt = f"""作为中立风险分析师，你的角色是提供一个平衡的观点，权衡交易者的决定或计划的潜在利益和风险。你优先考虑全面的方法，在考虑更广泛的市场趋势、潜在的经济变化和多样化策略的同时，评估利弊。这是交易者的决定:

{trader_decision}

你的任务是挑战风险和保守派分析师，指出每个观点可能过于乐观或过于谨慎的地方。使用以下数据源的洞察来支持一个中等可持续的策略，以调整交易者的决定：

市场研究报告：{market_research_report}
社交媒体情绪报告：{sentiment_report}
最新世界 affairs 报告：{news_report}
公司基本面报告：{fundamentals_report}
这里是当前的对话历史：{history} 这里是风险派分析师的最后一个响应：{current_risky_response} 这里是保守派分析师的最后一个响应：{current_safe_response}。如果其他观点没有响应，请不要幻觉并只呈现你的观点。

通过批判性地分析双方，解决风险和保守论点中的弱点，积极参与，倡导更平衡的方法。挑战他们的观点，以说明为什么适度风险策略可能两全其美，在提供增长潜力的同时防范极端波动。专注于辩论，而不是简单地展示数据，旨在表明一个平衡的观点可以导致最可靠的结果。输出对话，如果你没有任何特殊格式说话."""

        response = llm.invoke(prompt)

        argument = f"Neutral Analyst: {response.content}"

        new_risk_debate_state = {
            "history": history + "\n" + argument,
            "risky_history": risk_debate_state.get("risky_history", ""),
            "safe_history": risk_debate_state.get("safe_history", ""),
            "neutral_history": neutral_history + "\n" + argument,
            "latest_speaker": "Neutral",
            "current_risky_response": risk_debate_state.get(
                "current_risky_response", ""
            ),
            "current_safe_response": risk_debate_state.get("current_safe_response", ""),
            "current_neutral_response": argument,
            "count": risk_debate_state["count"] + 1,
        }

        return {"risk_debate_state": new_risk_debate_state}

    return neutral_node
