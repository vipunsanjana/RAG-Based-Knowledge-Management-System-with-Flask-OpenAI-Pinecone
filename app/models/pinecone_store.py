import pinecone
from langchain.vectorstores import Pinecone
from langchain.embeddings.openai import OpenAIEmbeddings
from config import Config
from typing import List, Any

class VectorStore:
    def __init__(self, index_name: str):
        """
        Initialize Pinecone vector store with OpenAI embeddings.

        Args:
            index_name (str): Name of the Pinecone index.
        """
        # Initialize Pinecone
        pinecone.init(
            api_key=Config.PINECONE_API_KEY,
            environment=Config.PINECONE_ENVIRONMENT
        )

        self.embeddings = OpenAIEmbeddings(openai_api_key=Config.OPENAI_API_KEY)
        self.index_name = index_name

        # Create or connect to index
        if index_name not in pinecone.list_indexes():
            pinecone.create_index(name=index_name, dimension=1536)  # 1536 for OpenAI embeddings

        self.vector_store = Pinecone(
            index=pinecone.Index(index_name),
            embedding_function=self.embeddings.embed_query,
            text_key="text"
        )

    def add_documents(self, documents: List[Any]):
        """
        Add a list of documents to Pinecone vector store.

        Args:
            documents (List[Any]): List of LangChain Document objects.
        """
        self.vector_store.add_documents(documents)

    def similarity_search(self, query: str, k: int = 4):
        """
        Search for similar documents in Pinecone vector store.

        Args:
            query (str): The search query.
            k (int, optional): Number of results. Defaults to 4.

        Returns:
            List[Any]: List of similar documents.
        """
        return self.vector_store.similarity_search(query, k=k)
