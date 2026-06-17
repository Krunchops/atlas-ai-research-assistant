from pydantic import BaseModel


class Report(BaseModel):

    executive_summary: str

    key_findings: list[str]

    technology_trends: list[str]

    opportunities: list[str]

    things_to_learn: list[str]

    projects_to_build: list[str]

    confidence_score: int

    final_verdict: str