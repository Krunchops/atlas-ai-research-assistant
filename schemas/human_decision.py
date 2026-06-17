from pydantic import BaseModel
class HumanDecision(BaseModel):
    continue_research:bool
    user_instruction:str
