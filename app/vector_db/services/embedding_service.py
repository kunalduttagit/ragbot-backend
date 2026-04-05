from langchain_huggingface import HuggingFaceEmbeddings
from functools import lru_cache

class EmbeddingService:
    """
    Manages lifecycle of local embedding model.
    Follows Single Responsibility Principle
    Args:
    - model_name: Name of the HuggingFace model to use for embeddings.

    """
    def __init__(self, model_name: str = "BAAI/bge-small-en-v1.5"):
        print(f"Initializing EmbeddingService with model: {model_name}")
        self.model_name = model_name

        self._embeddings = HuggingFaceEmbeddings(
            model_name=self.model_name,
            model_kwargs={'device': 'cpu'},
            encode_kwargs={'normalize_embeddings': True}
        )

    @property
    def get_model(self) -> HuggingFaceEmbeddings:
        """
        Returns the initialized HuggingFaceEmbeddings model.
        """
        return self._embeddings
    

@lru_cache
def get_embedding_service() -> EmbeddingService:
    """
    Factory function to get a singleton instance of EmbeddingService.
    Uses LRU cache to ensure only one instance is created.
    """
    return EmbeddingService()