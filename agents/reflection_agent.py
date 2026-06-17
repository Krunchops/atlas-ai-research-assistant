from langchain_groq import ChatGroq

from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

from schemas.reflection import (
    Reflection
)

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0  # Setting temperature to 0 keeps the model focused and precise
)
reflection_llm=llm.with_structured_output(Reflection)
def reflection_agent(state):
    research=state["research"]
    insights=state["insights"]
    prompt = [

        SystemMessage(
            content="""
            You are Atlas Reflection Agent.

            Critically evaluate the research.

            return:

            - Missing information -> list[str]
            - Confidence score of the insights -> int

            Think like a senior researcher.
            """
        ),

        HumanMessage(
            content=f"""
            Research:

            {research}

            Insights:

            {insights}
            """
        )

    ]

    response = reflection_llm.invoke(
        prompt
    )

    return {

        "reflection": response

    }