from langgraph.graph import (
    StateGraph,
    START,
    END
)
def route_after_review(state):
    decision=state["human_decision"]
    if decision["continue_research"]:
        if(state["human_revision_count"]<state["max_human_revision"]):
            return "research"
    return "recommendation"

def route_after_evaluation(state):
    evaluation=state["evaluation"]
    score=evaluation.score
    revision_count=state["evaluation_revision_count"]
    max_revisions=state["max_evaluation_revisions"]
    if(score>=80):
        return "accept"
    if(revision_count>=max_revisions):
        return "accept"
    return "revise"
from schemas.atlas_state import (
    AtlasState
)
from agents.report_agent import report_agent
from agents.research_agent import (
    research_agent
)

from agents.insight import (
    insight_agent
)

from agents.recommendation_agent import (
    recommendation_agent
)

from agents.reflection_agent import(
    reflection_agent
)
from agents.human_review_node import human_review_node
from agents.evaluator_agent import evaluator_agent
from agents.revision_agent import revision_agent
builder = StateGraph(
    AtlasState
)

builder.add_node(
    "research",
    research_agent
)

builder.add_node(
    "insight",
    insight_agent
)

builder.add_node(
    "recommendation",
    recommendation_agent
)

builder.add_node(
    "reflection",
    reflection_agent
)
builder.add_node(
    "human_review",
    human_review_node
)
builder.add_node(
    "evaluation",
    evaluator_agent
)
builder.add_node(
    "revision",
    revision_agent
)
builder.add_node("report",report_agent)
builder.add_edge(
    START,
    "research"
)

builder.add_edge(
    "research",
    "insight"
)

builder.add_edge(
    "insight",
    "reflection"
)
builder.add_edge(
    "reflection",
    "human_review"
)
builder.add_conditional_edges(
    "human_review",
    route_after_review,
    {
        "research":"research",
        "recommendation":"recommendation"
    }
)
builder.add_edge(
    "recommendation",
    "evaluation"
)
builder.add_conditional_edges(
    "evaluation",
    route_after_evaluation,
    {
        "accept":"report",
        "revise":"revision"
    }
)
builder.add_edge(
    "revision",
    "evaluation"
)
builder.add_edge(
    "report",
    END
)

atlas_graph = builder.compile()