import os
from qdrant_client import QdrantClient
from dotenv import load_dotenv 

load_dotenv()

def get_qdrant_client() -> QdrantClient:
    """Instantiates and returns a gRPC-enabled Qdrant client."""
    qdrant_url = os.getenv("QDRANT_CLUSTER_ENDPOINT")
    qdrant_api_key = os.getenv("QDRANT_API_KEY")

    return QdrantClient(
        url=qdrant_url,
        api_key=qdrant_api_key,
        prefer_grpc=True
    )