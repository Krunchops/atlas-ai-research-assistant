from typing import TypedDict, NotRequired
from schemas.insight import Insight
from schemas.recommendation import Recommendation
from schemas.reflection import Reflection
from schemas.human_decision import HumanDecision
from schemas.evaluation import Evaluation
from schemas.report import Report
class AtlasState(TypedDict):
    query:str
    research:str
    insights:Insight
    recommendations:Recommendation
    reflection:Reflection
    human_decision:HumanDecision | None
    report:Report
    research_iterations:int
    evaluation:Evaluation
    max_human_revision:int
    human_revision_count:int
    evaluation_revision_count:int
    max_evaluation_revisions:int
