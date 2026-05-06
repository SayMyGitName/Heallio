from pydantic import BaseModel
from typing import List

class NERRequest(BaseModel):
    text: str

class NERResponse(BaseModel):
    entities: List[str]