from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
from langchain_core.messages import (SystemMessage,HumanMessage)
from schemas.insight import Insight
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0  # Setting temperature to 0 keeps the model focused and precise
)
insight_llm=llm.with_structured_output(Insight)

def insight_agent(state):
    research=state["research"]
    prompt = [

        SystemMessage(
            content="""
            Analyze the research report.

            Extract:

            1. Key Findings
            2. Important Technologies
            3. Executive Summary

            Return structured insights.
            """
        ),

        HumanMessage(
            content=research
        )

    ]

    response = insight_llm.invoke(
        prompt
    )

    return {

        "insights": response

    }