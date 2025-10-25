import chromadb
from chromadb.utils import embedding_functions
from sentence_transformers import SentenceTransformer
import json
import os

# Initialize Chroma and embedding function
client = chromadb.Client()
embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
collection = client.get_or_create_collection(name="doctors", embedding_function=embedding_fn)

def init_db():
    """Load and embed doctor profiles."""
    with open("db/data/doctors.json", "r") as f:
        doctors = json.load(f)
    
    if collection.count() == 0:
        texts = [f"{doc['name']} - {doc['specialty']}: {doc['bio']}" for doc in doctors]
        ids = [doc['id'] for doc in doctors]
        metadatas = [{"specialty": doc['specialty'], "location": doc['location']} for doc in doctors]
        collection.add(documents=texts, ids=ids, metadatas=metadatas)

def query_doctors(query_text: str, n_results: int = 3):
    """Query Chroma DB for similar doctors."""
    results = collection.query(query_texts=[query_text], n_results=n_results)
    return [{"document": doc, "metadata": meta} for doc, meta in zip(results['documents'][0], results['metadatas'][0])]

# Initialize DB on startup
init_db()