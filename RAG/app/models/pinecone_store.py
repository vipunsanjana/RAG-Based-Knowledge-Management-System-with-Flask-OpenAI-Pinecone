from pinecone import Pinecone, ServerlessSpec
from langchain.vectorstores import Pinecone as LangchainPinecone
from langchain.embeddings.openai import OpenAIEmbeddings
from config import Config
from typing import List, Any

class VectorStore:
    def __init__(self, index_name: str):
        """
        Initialize Pinecone vector store with OpenAI embeddings.
        """
        # Initialize Pinecone client (new way)
        self.pc = Pinecone(api_key=Config.PINECONE_API_KEY)

        self.embeddings = OpenAIEmbeddings(openai_api_key=Config.OPENAI_API_KEY)
        self.index_name = index_name

        # ✅ Create index if not exists
        if index_name not in [idx["name"] for idx in self.pc.list_indexes()]:
            self.pc.create_index(
                name=index_name,
                dimension=1536,  # embedding size for text-embedding-ada-002
                metric="cosine",
                spec=ServerlessSpec(
                    cloud="aws",  # or "gcp"
                    region=Config.PINECONE_ENVIRONMENT
                )
            )

        # Connect to index
        self.index = self.pc.Index(index_name)

        # Wrap with LangChain's Pinecone
        self.vector_store = LangchainPinecone(
            index=self.index,
            embedding_function=self.embeddings.embed_query,
            text_key="text"
        )

    def add_documents(self, documents: List[Any]):
        """Add documents to Pinecone vector store."""
        self.vector_store.add_documents(documents)

    def similarity_search(self, query: str, k: int = 4):
        """Search similar docs in Pinecone vector store."""
        return self.vector_store.similarity_search(query, k=k)
