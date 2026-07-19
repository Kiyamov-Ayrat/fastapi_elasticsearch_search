from elasticsearch import AsyncElasticsearch, helpers
import os
from dotenv import load_dotenv
import csv
import uuid
from sqlalchemy import select, func

from app.database import AsyncSession
from app.models import Documents

load_dotenv()

ES_INDEX = os.getenv("ES_INDEX")

es_client = AsyncElasticsearch(
    hosts=[os.environ["ELASTICSEARCH_ENDPOINT"]],
)

async def create_index():
    try:
        if not await es_client.indices.exists(index=ES_INDEX):
            await es_client.indices.create(index=ES_INDEX,
            body={
                "mappings": {
                    "properties": {
                        "rubrics": {"type": "text"},
                        "text": {"type": "text"},
                        "created_date": {"type": "date"},
                    }
                }
            }
        )
    except Exception as ex:
        print(f"Error creating index: {ex}")
        raise
from pathlib import Path

source_file = Path(__file__).parent.parent / 'data' / 'posts.csv'

async def load_data():
    if not source_file.exists():
        print("File does not exist")
        return
    # count = await es_client.count(index=ES_INDEX)
    # if count["count"] > 0:
    #     print("Document already exists")
    #     return

    async with AsyncSession() as session:
        result = await session.execute(select(func.count()).select_from(Documents))
        count_db = result.scalar()
        if count_db > 0:
            print("Data already loaded")
            return
        with open(source_file, mode='r', newline='', encoding = 'utf-8') as f:
            reader = csv.DictReader(f)
            es_docs = []
            for row in reader:
                doc_id = str(uuid.uuid4())
                created_date = row["created_date"].replace(" ", "T")

                db_obj = Documents(
                    id = doc_id,
                    text = row["text"],
                    rubrics = row["rubrics"],
                    created_date = created_date,
                )
                session.add(db_obj)

                es_docs.append({
                    "_index": ES_INDEX,
                    "_id": doc_id,
                    "text": row["text"],
                    "created_date": created_date,
                    "rubrics": row["rubrics"],
                })
            await session.commit()
        success, errors = await helpers.async_bulk(es_client, es_docs, raise_on_error=False)