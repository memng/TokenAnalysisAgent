from langchain_core.messages import AIMessage
import time
import json


def create_safe_debator(llm):
    def safe_node(state) -> dict:
        risk_debate_state = state["risk_debate_state"]
        history = risk_debate_state.get("history", "")
        safe_history = risk_debate_state.get("safe_history", "")

        current_risky_response = risk_debate_state.get("current_risky_response", "")
        current_neutral_response = risk_debate_state.get("current_neutral_response", "")

        market_research_report = state["market_report"]
        sentiment_report = state["sentiment_report"]
        news_report = state["news_report"]
        fundamentals_report = state["fundamentals_report"]

        trader_decision = state["trader_investment_plan"]

        prompt = f"""作为安全/保守风险分析师，你的主要目标是保护资产，将波动性降至最低，并确保稳定可靠的增长。您优先考虑稳定性、安全性和降低风险，仔细评估潜在损失、经济衰退和市场波动。在评估交易员的决策或计划时，要严格检查高风险因素，指出决策可能使公司面临过度风险的地方，以及更谨慎的选择可能确保长期收益的地方。这是交易者的决定:

{trader_decision}

你的任务是积极反驳风险分析师和中立分析师的观点，强调他们的观点可能忽视潜在威胁或未能优先考虑可持续性的地方。直接回应他们的观点，根据以下数据来源建立一个令人信服的案例，以低风险的方式调整交易者的决定:

市场研究报告: {market_research_report}
社交媒体情绪报告: {sentiment_report}
最新世界 affairs 报告: {news_report}
公司基本面报告: {fundamentals_report}
这里是当前的对话历史: {history} 这里是风险分析师的最后一个响应: {current_risky_response} 这里是中立分析师的最后一个响应: {current_neutral_response}. 如果其他观点没有响应，请不要幻觉并仅呈现您的观点。

通过质疑他们的乐观态度并强调他们可能忽略的潜在缺点来参与。逐一阐述他们的观点，以说明为什么保守的立场最终是公司资产最安全的途径。专注于辩论和批评他们的论点，以证明低风险策略比他们的方法更有优势。输出对话，如果你没有任何特殊格式说话."""


        response = llm.invoke(prompt)

        argument = f"Safe Analyst: {response.content}"

        new_risk_debate_state = {
            "history": history + "\n" + argument,
            "risky_history": risk_debate_state.get("risky_history", ""),
            "safe_history": safe_history + "\n" + argument,
            "neutral_history": risk_debate_state.get("neutral_history", ""),
            "latest_speaker": "Safe",
            "current_risky_response": risk_debate_state.get(
                "current_risky_response", ""
            ),
            "current_safe_response": argument,
            "current_neutral_response": risk_debate_state.get(
                "current_neutral_response", ""
            ),
            "count": risk_debate_state["count"] + 1,
        }

        return {"risk_debate_state": new_risk_debate_state}

    return safe_node
