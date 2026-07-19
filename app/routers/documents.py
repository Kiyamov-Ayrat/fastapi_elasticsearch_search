from fastapi import APIRouter

from app.schemas import SearchResponse, SearchRequest
from app.services.documents import search, delete_document
from app.database import SessionDep

router = APIRouter()

@router.post("/search", response_model=SearchResponse)
async def search_doc(session: SessionDep, search_request: SearchRequest):
    return await search(session, search_request)

@router.delete("/documents/{id}", status_code=204)
async def delete_doc(session: SessionDep, id: str):
    return await delete_document(session, id)


