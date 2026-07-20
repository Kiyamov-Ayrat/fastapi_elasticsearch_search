from pydantic import BaseModel
from datetime import datetime

class SearchRequest(BaseModel):
    query: str

class DocumentResponse(BaseModel):
    id: str
    text: str
    rubrics: list[str]
    created_date: datetime

class SearchResponse(BaseModel):
    results: list[DocumentResponse]

