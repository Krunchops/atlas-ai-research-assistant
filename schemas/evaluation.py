from pydantic import BaseModel
class Evaluation(BaseModel):
    score:int
    strength_of_the_result:list[str]
    weakness_of_the_result:list[str]
    improvement_suggestions:list[str]
    final_verdict:str