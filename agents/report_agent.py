from langchain_groq import ChatGroq

from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

from schemas.report import (
    Report
)

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0  # Setting temperature to 0 keeps the model focused and precise
)

report_llm = (
    llm.with_structured_output(
        Report
    )
)


def report_agent(state):

    research = state["research"]

    insights = state["insights"]

    recommendations = (
        state["recommendations"]
    )

    evaluation = (
        state["evaluation"]
    )

    prompt = [

        SystemMessage(
            content="""
            You are Atlas Report Writer.

            Create a professional
            research report.

            Synthesize:

            Research

            Insights

            Recommendations

            Evaluation

            into a concise
            executive report.

            Return the following only ,in the given data type:
                executive_summary: str

                key_findings: list[str]

                technology_trends: list[str]

                opportunities: list[str]

                things_to_learn: list[str]

                projects_to_build: list[str]

                confidence_score: int

                final_verdict: str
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

            Evaluation:

            {evaluation}
            """
        )
    ]

    response = report_llm.invoke(
        prompt
    )

    return {

        "report": response
    }