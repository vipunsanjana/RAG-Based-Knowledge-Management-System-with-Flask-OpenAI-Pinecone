from langchain.chat_models import ChatOpenAI
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from config import Config
from typing import Any

class LLMService:
    def __init__(self, vector_store: Any):
        """
        Initialize the LLM service with a ChatOpenAI model, conversation memory,
        and a retrieval chain connected to the provided vector store.

        Args:
            vector_store (Any): An object containing a vector_store with a retriever.
        """
        self.llm = ChatOpenAI(
            temperature=0.7,
            model_name="gpt-3.5-turbo",
            openai_api_key=Config.OPENAI_API_KEY
        )

        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )

        self.chain = ConversationalRetrievalChain.from_llm(
            llm=self.llm,
            retriever=vector_store.vector_store.as_retriever(),
            memory=self.memory
        )

    def get_response(self, query: str) -> str:
        """
        Get a response from the LLM for the given query.

        Args:
            query (str): The user's question.

        Returns:
            str: The answer from the LLM or an error message if failed.
        """
        try:
            response = self.chain({"question": query})
            return response['answer']
        except Exception as e:
            print(f"Error getting LLM response: {e}")
            return "I encountered an error processing your request."
