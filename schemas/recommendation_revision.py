from pydantic import BaseModel


class RecommendationRevision(BaseModel):

    things_to_learn: list[str]

    projects_to_build: list[str]

    opportunities_to_pursue: list[str]