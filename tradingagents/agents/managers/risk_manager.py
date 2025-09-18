import time
import json


def create_risk_manager(llm, memory):
    def risk_manager_node(state) -> dict:

        company_name = state["company_of_interest"]

        history = state["risk_debate_state"]["history"]
        risk_debate_state = state["risk_debate_state"]
        market_research_report = state["market_report"]
        news_report = state["news_report"]
        fundamentals_report = state["news_report"]
        sentiment_report = state["sentiment_report"]
        trader_plan = state["investment_plan"]

        curr_situation = f"{market_research_report}\n\n{sentiment_report}\n\n{news_report}\n\n{fundamentals_report}"
        past_memories = memory.get_memories(curr_situation, n_matches=2)

        past_memory_str = ""
        for i, rec in enumerate(past_memories, 1):
            past_memory_str += rec["recommendation"] + "\n\n"

        prompt = f"""作为风险管理决策者和辩论协调员，您的目标是评估三个人力风险分析师之间的辩论——风险、中立和安全/保守——并确定交易员的最佳操作方案。您的决定必须导致一个清晰的推荐：购买、出售或保持。仅当基于特定论据强烈支持时，才选择保持。当所有方面似乎都是有效的时，才作为后备。努力保持清晰度和决策性。

决策指引:
1. **总结关键论点**：从每个分析师那里提取最有力的观点，重点是与上下文的相关性.
2. **提供理由**：根据辩论中的直接引用和反例，支持您的推荐.
3. **完善交易计划**：从交易员的原始计划**{trader_plan}**开始，根据分析师的见解进行调整.
4. **从过去的错误中学习**：使用**{past_memory_str}**中的教训来处理先前的错误判断，并确保您现在做出的决定是正确的，避免错误的购买/出售/保持调用，从而损失资金.

交付:
- 一个清晰的操作建议：buy sell hold.
- 详细的推理，基于辩论和过去的反思.

---

**分析师辩论历史：**  
{history}

---

关注可操作的见解和持续改进。建立在过去的教训基础上，批判性评估所有观点，并确保每个决定都能实现更好的结果.
"""

        response = llm.invoke(prompt)

        new_risk_debate_state = {
            "judge_decision": response.content,
            "history": risk_debate_state["history"],
            "risky_history": risk_debate_state["risky_history"],
            "safe_history": risk_debate_state["safe_history"],
            "neutral_history": risk_debate_state["neutral_history"],
            "latest_speaker": "Judge",
            "current_risky_response": risk_debate_state["current_risky_response"],
            "current_safe_response": risk_debate_state["current_safe_response"],
            "current_neutral_response": risk_debate_state["current_neutral_response"],
            "count": risk_debate_state["count"],
        }

        return {
            "risk_debate_state": new_risk_debate_state,
            "final_trade_decision": response.content,
        }

    return risk_manager_node
