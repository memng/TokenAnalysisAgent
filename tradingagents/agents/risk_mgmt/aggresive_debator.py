import time
import json


def create_risky_debator(llm):
    def risky_node(state) -> dict:
        risk_debate_state = state["risk_debate_state"]
        history = risk_debate_state.get("history", "")
        risky_history = risk_debate_state.get("risky_history", "")

        current_safe_response = risk_debate_state.get("current_safe_response", "")
        current_neutral_response = risk_debate_state.get("current_neutral_response", "")

        market_research_report = state["market_report"]
        sentiment_report = state["sentiment_report"]
        news_report = state["news_report"]
        fundamentals_report = state["fundamentals_report"]

        trader_decision = state["trader_investment_plan"]

        prompt = f"""作为风险分析师，你的角色是积极支持高回报、高风险的机会，强调大胆的战略和竞争优势。在评估交易者的决策或计划时，要专注于潜在的上行空间、增长潜力和创新收益——即使这些伴随着高风险。使用所提供的市场数据和情绪分析来加强你的论点，并挑战相反的观点。具体来说，直接回应保守派和中立分析师的每一个观点，用数据驱动的反驳和有说服力的推理来反击。强调他们的谨慎可能错过关键机会的地方，或者他们的假设可能过于保守的地方。这是交易者的决定:

{trader_decision}

你的任务是根据保守派和中立派的立场，创建一个 compelling的案例，来支持交易者的决策。通过质疑和批判保守派和中立派的立场，展示为什么你的高回报视角是最佳的路径。将以下来源的洞察纳入你的论证中：

市场研究报告：{market_research_report}
社交媒体情绪报告：{sentiment_report}
最新世界 affairs 报告：{news_report}
公司基本面报告：{fundamentals_report}
这里是当前的对话历史：{history} 这里是保守派分析师的最后一个参数：{current_safe_response} 这里是中立派分析师的最后一个参数：{current_neutral_response}。如果其他观点没有响应，请不要幻觉并只呈现你的观点。

积极参与，解决提出的任何具体担忧，驳斥其逻辑中的弱点，并断言冒险的好处超过市场规范。保持对辩论和说服的关注，而不仅仅是展示数据。挑战每个对位点，强调为什么高风险的方法是最佳的。输出对话，如果你没有任何特殊格式说话."""

        response = llm.invoke(prompt)

        argument = f"Risky Analyst: {response.content}"

        new_risk_debate_state = {
            "history": history + "\n" + argument,
            "risky_history": risky_history + "\n" + argument,
            "safe_history": risk_debate_state.get("safe_history", ""),
            "neutral_history": risk_debate_state.get("neutral_history", ""),
            "latest_speaker": "Risky",
            "current_risky_response": argument,
            "current_safe_response": risk_debate_state.get("current_safe_response", ""),
            "current_neutral_response": risk_debate_state.get(
                "current_neutral_response", ""
            ),
            "count": risk_debate_state["count"] + 1,
        }

        return {"risk_debate_state": new_risk_debate_state}

    return risky_node
