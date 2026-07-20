from fastapi import HTTPException
from sqlalchemy import select
from app.elastic import es_client, ES_INDEX
from app.schemas import SearchResponse, SearchRequest, DocumentResponse
from app.database import SessionDep
from app.models import Documents


async def search(session: SessionDep, query: SearchRequest):
    body = {"query": {
        "match": {"text": query.query}
    },
        "size": 20
    }
    try:
        result = await es_client.search(index=ES_INDEX, body=body)
        hits = result["hits"]["hits"]
        ids = [hit["_id"] for hit in hits]

        db_result = await session.execute(
            select(Documents).where(Documents.id.in_(ids)).
            order_by(Documents.created_date.asc())
        )
        documents = {doc.id: doc for doc in db_result.scalars().all()}

        results = []
        for hit in hits:
            doc = documents.get(hit["_id"])
            if doc:
                results.append(DocumentResponse(
                    id = doc.id,
                    text = doc.text,
                    rubrics = doc.rubrics,
                    created_date = doc.created_date,
                ))
        return SearchResponse(
            results = results
        )
    except Exception as e:
        status_code = getattr(e, "status_code", 500)

        raise HTTPException(status_code=status_code, detail=str(e))


async def delete_document(session: SessionDep, id: str):
    doc = await session.get(Documents, id)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    try:
        await es_client.delete(index=ES_INDEX, id=id)
        await session.delete(doc)
        await session.commit()
    except Exception as e:
        status_code = getattr(e, "status_code", 500)
        raise HTTPException(status_code=status_code, detail=str(e))
