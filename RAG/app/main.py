from flask import Flask, request, jsonify
from models.pinecone_store import VectorStore
from services.s3_storage import S3Storage
from services.llm import LLMService
from config import Config
import os
from langchain.document_loaders import TextLoader, PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
import tempfile
import shutil
import logging
from typing import List
from flask_cors import CORS

# Initialize Flask app
app = Flask(__name__)

# Enable CORS for your React frontend
CORS(app, resources={r"/*": {"origins": ["http://localhost:5173", "http://localhost:3000"]}})

# Initialize services
vector_store = VectorStore(Config.PINECONE_INDEX_NAME)
storage_service = S3Storage()
llm_service = LLMService(vector_store)

# Configure logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)


@app.route('/health')
def health():
    return jsonify({"status": "ok"}), 200


def process_document(file) -> List:
    """Process uploaded document and return text chunks."""
    data_dir = os.path.join(os.getcwd(), "data")
    os.makedirs(data_dir, exist_ok=True)
    temp_path = os.path.join(data_dir, file.filename)
    
    
    try:
        file.save(temp_path)
        logger.debug(f"Saved file to {temp_path}")

        if file.filename.endswith('.pdf'):
            loader = PyPDFLoader(temp_path)
        elif file.filename.endswith('.txt'):
            loader = TextLoader(temp_path)
        else:
            raise ValueError("Unsupported file type")

        documents = loader.load()

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        return text_splitter.split_documents(documents)

    finally:
        if os.path.exists(temp_path):
            shutil.rmtree(temp_path, ignore_errors=True)


@app.route('/upload', methods=['POST'])
def upload_document():
    """Upload and process document."""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400

        file = request.files['file']

        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400

        if not file.filename.endswith(('.txt', '.pdf')):
            return jsonify({'error': 'Only .txt and .pdf files are supported'}), 400

        text_chunks = process_document(file)

        file.seek(0)
        if not storage_service.upload_file(file, file.filename):
            return jsonify({'error': 'Failed to upload file to S3'}), 500

        vector_store.add_documents(text_chunks)

        return jsonify({
            'message': 'File uploaded and processed successfully',
            'chunks_processed': len(text_chunks)
        })

    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return jsonify({'error': f'Unexpected error: {str(e)}'}), 500


@app.route('/query', methods=['POST'])
def query():
    """Handle user query and return response from LLM service."""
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
