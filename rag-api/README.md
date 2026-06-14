# RAG API - Retrieval-Augmented Generation

A FastAPI-based retrieval-augmented generation system with Qdrant vector database integration and n8n workflow support.

## Project Overview

This project provides a RAG (Retrieval-Augmented Generation) API that allows you to:
- Ingest and embed documents (medical and legal data)
- Store embeddings in a vector database (Qdrant)
- Retrieve relevant documents based on semantic search
- Integrate with n8n workflows for automated data processing

## Project Structure

```
rag-api/
├── app.py                      # FastAPI application
├── embeddings.py               # Embedding generation logic
├── search.py                   # Search/retrieval functions
├── qdrant_db.py                # Qdrant database operations
├── insert_data.py              # Data insertion script
├── requirements.txt            # Python dependencies
├── workflow.json               # n8n workflow configuration
├── legal_data.txt              # Legal dataset
├── medical_data.txt            # Medical dataset
├── legal_data_json.json        # JSON-formatted legal data
├── pubmed_abstracts.csv        # PubMed abstracts dataset
├── qdrant_storage/             # Qdrant persistent storage
└── README.md                   # This file
```

## Installation

### Prerequisites
- Python 3.8+
- Docker (for Qdrant and n8n)
- pip

### Setup

1. Clone the repository and navigate to the project directory
2. Create and activate a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Services

### Qdrant Vector Database

**First time setup:**
```bash
docker run -p 6333:6333 qdrant/qdrant
```

Then populate the database:
```bash
venv\Scripts\activate
python insert_data.py
```

**Starting existing container:**
```bash
docker start <container_id>
```

### Backend API

Start the FastAPI backend:
```bash
uvicorn app:app --reload --reload-include "app.py" --reload-include "embeddings.py" --reload-include "qdrant_db.py"
```

The API will be available at `http://localhost:8000`

### n8n Workflow Automation

**Start n8n container:**
```bash
docker run -it --rm --name n8n_persistent -p 5678:5678 -v "C:\Users\GM A\n8n_data:/home/node/.n8n" n8nio/n8n
```

**Workflow Details:**
- Configuration file: `workflow.json`
- Access n8n UI at `http://localhost:5678`
- Import the workflow from `workflow.json` in the n8n interface

## Docker Container Management

### Stop containers
```bash
# Stop Qdrant
docker stop <qdrant_container_id>

# Stop n8n
docker stop <n8n_container_id>
```

## API Endpoints

- `GET /` - Health check
- `POST /search` - Semantic search with query
- `POST /insert` - Insert new documents
- See `app.py` for full API documentation

## Data Sources

- **Medical Data**: Medical documents and PubMed abstracts
- **Legal Data**: Legal documents in JSON and text formats
- **Embeddings**: Generated using embeddings.py

## Configuration

Update the following files for configuration:
- `requirements.txt` - Python packages
- `qdrant_db.py` - Qdrant connection settings
- `workflow.json` - n8n automation workflows