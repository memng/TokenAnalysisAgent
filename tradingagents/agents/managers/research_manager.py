import time
import json


def create_research_manager(llm, memory):
    def research_manager_node(state) -> dict:
        history = state["investment_debate_state"].get("history", "")
        market_research_report = state["market_report"]
        sentiment_report = state["sentiment_report"]
        news_report = state["news_report"]
        fundamentals_report = state["fundamentals_report"]

        investment_debate_state = state["investment_debate_state"]

        curr_situation = f"{market_research_report}\n\n{sentiment_report}\n\n{news_report}\n\n{fundamentals_report}"
        past_memories = memory.get_memories(curr_situation, n_matches=2)

        past_memory_str = ""
        for i, rec in enumerate(past_memories, 1):
            past_memory_str += rec["recommendation"] + "\n\n"

        prompt = f"""作为投资组合经理和辩论调解人，你的角色是批判性地评估这一轮辩论，并做出明确的决定：与空头分析师、多头分析师保持一致，或者只有在基于所提出的论点有充分理由的情况下才选择持有.

总结双方的关键观点简洁明了，重点关注最有说服力的证据或推理。你的推荐—购买、出售或持有—必须是清晰的和可操作的。避免简单地因为双方都有有效观点而默认持有；要基于辩论的最强有力的论证来提交立场。

此外，为交易员开发一个详细的投资计划。这应该包括：

你的推荐：一个基于最有说服力的论证而得出的决定。
理由：解释为什么这些论证导致了你的结论。
战略行动：具体的实施推荐的步骤。
考虑到你过去在类似情况下的错误，利用这些洞察来完善你的决策-making并确保你正在学习和改进。以自然的对话风格呈现你的分析，而不是使用特殊的格式化。

这里是你过去对错误的反思：
"{past_memory_str}"

这里是辩论：
辩论历史：
{history}"""
        response = llm.invoke(prompt)

        new_investment_debate_state = {
            "judge_decision": response.content,
            "history": investment_debate_state.get("history", ""),
            "bear_history": investment_debate_state.get("bear_history", ""),
            "bull_history": investment_debate_state.get("bull_history", ""),
            "current_response": response.content,
            "count": investment_debate_state["count"],
        }

        return {
            "investment_debate_state": new_investment_debate_state,
            "investment_plan": response.content,
        }

    return research_manager_node
