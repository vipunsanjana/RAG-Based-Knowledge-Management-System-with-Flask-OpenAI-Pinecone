from flask import Flask, request, render_template, jsonify
from models.pinecone_store import VectorStore
from services.s3_storage import S3Storage
from services.llm import LLMService
from config import Config
import os
from langchain.document_loaders import TextLoader, PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
import tempfile
import logging
from typing import List
from flask_cors import CORS

# Initialize Flask app
app = Flask(__name__)

# Enable CORS if needed
CORS(app)

# Initialize services
vector_store = VectorStore(Config.VECTOR_DB_PATH)
storage_service = S3Storage()
llm_service = LLMService(vector_store)

# Configure logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)


@app.route('/')
def index():
    """Render the home page."""
    return render_template('index.html')


def process_document(file) -> List:
    """
    Process uploaded document and return text chunks.

    Args:
        file: Uploaded file object.

    Returns:
        List of document chunks.
    """
    temp_dir = tempfile.mkdtemp()
    temp_path = os.path.join(temp_dir, file.filename)
    
    try:
        # Save file temporarily
        file.save(temp_path)

        # Load file based on type
        if file.filename.endswith('.pdf'):
            loader = PyPDFLoader(temp_path)
        elif file.filename.endswith('.txt'):
            loader = TextLoader(temp_path)
        else:
            raise ValueError("Unsupported file type")

        documents = loader.load()

        # Split text into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        text_chunks = text_splitter.split_documents(documents)
        return text_chunks

    finally:
        # Clean up temporary files
        if os.path.exists(temp_path):
            os.remove(temp_path)
        if os.path.exists(temp_dir):
            os.rmdir(temp_dir)


@app.route('/upload', methods=['POST'])
def upload_document():
    """
    Handle file upload:
    1. Process document into text chunks.
    2. Upload original file to S3.
    3. Add chunks to vector store.
    """
    try:
        logger.debug("Upload endpoint called")
        
        if 'file' not in request.files:
            logger.warning("No file in request")
            return jsonify({'error': 'No file provided'}), 400

        file = request.files['file']

        if file.filename == '':
            logger.warning("Empty filename")
            return jsonify({'error': 'No file selected'}), 400

        if not file.filename.endswith(('.txt', '.pdf')):
            logger.warning(f"Unsupported file type: {file.filename}")
            return jsonify({'error': 'Only .txt and .pdf files are supported'}), 400

        logger.debug(f"Processing file: {file.filename}")
        text_chunks = process_document(file)
        logger.debug(f"Document processed into {len(text_chunks)} chunks")

        # Upload original file to S3
        file.seek(0)
        if not storage_service.upload_file(file, file.filename):
            logger.error("Failed to upload file to S3")
            return jsonify({'error': 'Failed to upload file to S3'}), 500
        logger.debug("File uploaded to S3")

        # Add chunks to vector store
        vector_store.add_documents(text_chunks)
        logger.debug("Documents added to vector store")

        return jsonify({
            'message': 'File uploaded and processed successfully',
            'chunks_processed': len(text_chunks)
        })

    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return jsonify({'error': f'Unexpected error: {str(e)}'}), 500


@app.route('/query', methods=['POST'])
def query():
    """
    Handle user query and return response from LLM service.
    """
    data = request.json
    if not data or 'question' not in data:
        return jsonify({'error': 'No question provided'}), 400

    try:
        response = llm_service.get_response(data['question'])
        return jsonify({'response': response})
    except Exception as e:
        logger.error(f"Error processing query: {str(e)}")
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
