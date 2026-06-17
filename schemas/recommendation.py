from pydantic import BaseModel


class Recommendation(BaseModel):

    things_to_learn: list[str]

    projects_to_build: list[str]

    opportunities: list[str]