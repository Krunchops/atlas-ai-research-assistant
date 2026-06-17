from langchain_groq import ChatGroq

from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

from schemas.recommendation import (
    Recommendation
)

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0  # Setting temperature to 0 keeps the model focused and precise
)

recommendation_llm = (
    llm.with_structured_output(
        Recommendation
    )
)
def recommendation_agent(state):
    insights = state["insights"]
    reflections=state["reflection"]
    prompt = [

        SystemMessage(
            content="""
            You are Atlas Recommendation Agent.

            Based on the insights and reflections:

            Return the following in the given data types:

            1. Things to learn -> list[str]
            2. Projects to build -> list[str]
            3. Opportunities -> list[str]

            Be specific.
            Think like a top technology strategist.
            """
        ),

        HumanMessage(
            content=f"""
            insights:
            {str(insights)}

            reflection:
            {str(reflections)}
            
            """
        )

    ]

    response = recommendation_llm.invoke(
        prompt
    )

    return {

        "recommendations": response

    }