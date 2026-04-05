from langchain_text_splitters import RecursiveCharacterTextSplitter
from typing import List
from langchain_core.documents import Document
from qdrant_client.models import Distance, VectorParams
from ....vector_db.services.qdrant_service import get_qdrant_client
from ....vector_db.services.embedding_service import get_embedding_service
from langchain_qdrant import QdrantVectorStore

COLLECTION_NAME = "my_collection"
VECTOR_SIZE = 384  # BAAI/bge-small-en-v1.5 output dimension

def process_and_store_text(raw_docs : List[Document]):
    """
    Processes raw text documents and stores them in the vector database.
    Args:
        raw_docs (List[Document]): A list of raw text documents to be processed and stored.
    """    

    #1. Chunking
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        add_start_index=True
    )

    chunked_documents = text_splitter.split_documents(raw_docs)

    #2. Get Qdrant & Embedding clients (Singleton)
    qdrant_client = get_qdrant_client()
    embeddings = get_embedding_service().get_model

    #3. Create collection if it doesn't exist
    existing = [c.name for c in qdrant_client.get_collections().collections]
    if COLLECTION_NAME not in existing:
        qdrant_client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(size=VECTOR_SIZE, distance=Distance.COSINE)
        )

    #4. Store in vector database
    vector_store = QdrantVectorStore(
        client=qdrant_client,
        collection_name=COLLECTION_NAME,
        embedding=embeddings
    )
    vector_store.add_documents(chunked_documents)
    print(f"Successfully embedded {len(chunked_documents)} chunks in the background.")
