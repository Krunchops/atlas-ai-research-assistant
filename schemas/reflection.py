from pydantic import BaseModel

class Reflection(BaseModel):
    missing_information:list[str]

    confidence_score: int
    reflection_summary:str