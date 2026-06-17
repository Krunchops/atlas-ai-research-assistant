from pydantic import BaseModel
class Insight(BaseModel):
    key_findings:list[str]
    important_technologies:list[str]
    summary:str
    
