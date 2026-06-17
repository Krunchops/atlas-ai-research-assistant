from langchain_groq import ChatGroq

from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

from schemas.recommendation_revision import (
    RecommendationRevision
)

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0  # Setting temperature to 0 keeps the model focused and precise
)

revision_llm = (
    llm.with_structured_output(
        RecommendationRevision
    )
)


def revision_agent(state):

    recommendations = (
        state["recommendations"]
    )

    evaluation = (
        state["evaluation"]
    )

    prompt = [

        SystemMessage(
            content="""
            You are Atlas Revision Agent.

            Improve recommendations
            using evaluator feedback.

            Focus on:

            - Fixing weaknesses

            - Applying improvement suggestions

            - Increasing actionability

            - Increasing specificity

            Return the following in the given data types:

            1. things_to_learn -> list[str]
            2. projects_to_build -> list[str]
            3. opportunities_to_pursue -> list[str]


            """
        ),

        HumanMessage(
            content=f"""
            Current Recommendations:

            {recommendations}

            Evaluation Score:

            {evaluation.score}

            Weaknesses:

            {evaluation.weakness_of_the_result}

            Improvement Suggestions:

            {evaluation.improvement_suggestions}

            Create improved recommendations.
            """
        )
    ]

    response = revision_llm.invoke(
        prompt
    )

    return {

        "recommendations": response,

        "evaluation_revision_count":
        state[
            "evaluation_revision_count"
        ] + 1
    }