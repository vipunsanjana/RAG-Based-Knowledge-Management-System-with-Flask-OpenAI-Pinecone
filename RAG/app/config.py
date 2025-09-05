import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """
    Configuration class to hold all environment variables and constants.
    """
    # OpenAI API Key
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

    # AWS Credentials
    AWS_ACCESS_KEY = os.getenv('AWS_ACCESS_KEY')
    AWS_SECRET_KEY = os.getenv('AWS_SECRET_KEY')
    AWS_BUCKET_NAME = os.getenv('AWS_BUCKET_NAME')

    # Pinecone Configuration
    PINECONE_API_KEY = os.getenv('PINECONE_API_KEY')
    PINECONE_ENVIRONMENT = os.getenv('PINECONE_ENVIRONMENT') 
    PINECONE_INDEX_NAME = os.getenv('PINECONE_INDEX_NAME') 

    # Optional: Add other settings
    DEBUG = os.getenv('DEBUG', 'True').lower() in ('true', '1', 't')
