from langchain_groq import ChatGroq

from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

from schemas.evaluation import (
    Evaluation
)

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0  # Setting temperature to 0 keeps the model focused and precise
)

evaluation_llm = (
    llm.with_structured_output(
        Evaluation
    )
)


def evaluator_agent(state):
    print("\n INSIDE EVALUATOR AGENT")
    research = state["research"]

    insights = state["insights"]

    recommendations = (
        state["recommendations"]
    )

    prompt = [

        SystemMessage(
            content="""
            You are Atlas Evaluator.

            Evaluate the final recommendations.

            Return only these with the given data types:

            strength_of_the_result-> list[str]
            weakness_of_the_result-> list[str]
            improvement_suggestions-> list[str]
            final_verdict-> str
            score-> int
             
            CRITICAL: All strings inside arrays (e.g., things_to_learn, projects_to_build) MUST be enclosed in valid JSON double-quotes ("). Never use single quotes (') to wrap strings in JSON arrays. If a string contains an apostrophe, escape it cleanly (e.g., \"Tesla's AI\").
            """
        ),

        HumanMessage(
            content=f"""
            Research:

            {research}

            Insights:

            {insights}

            Recommendations:

            {recommendations}
            """
        )
    ]

    response = (
        evaluation_llm.invoke(
            prompt
        )
    )

    return {

        "evaluation": response

    }