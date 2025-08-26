from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class NewsBase(BaseModel):
    title: str
    content: str
    author: str
    
class NewsCreate(NewsBase):
    pass

class NewsUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    author: Optional[str] = None
   
class NewsResponse(NewsBase):
    model_config = ConfigDict(from_attributes=True)
    id: int