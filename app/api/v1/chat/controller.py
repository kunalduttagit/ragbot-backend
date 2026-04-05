from fastapi import APIRouter
from pydantic import BaseModel
from langchain_qdrant import QdrantVectorStore
from app.vector_db.services.qdrant_service import get_qdrant_client
from app.vector_db.services.embedding_service import get_embedding_service

COLLECTION_NAME = "my_collection"

class Prompt(BaseModel):
    prompt: str

router = APIRouter()

@router.post('/')
async def chat(body: Prompt):
    qdrant_client = get_qdrant_client()
    embeddings = get_embedding_service().get_model

    vector_store = QdrantVectorStore(
        client=qdrant_client,
        collection_name=COLLECTION_NAME,
        embedding=embeddings
    )

    results = vector_store.similarity_search(body.prompt, k=3)

    return {
        "query": body.prompt,
        "results": [
            {"content": doc.page_content, "source": doc.metadata.get("source")}
            for doc in results
        ]
    }
