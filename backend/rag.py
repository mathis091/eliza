import os

os.environ["TRANSFORMERS_OFFLINE"] = "1"
os.environ["HF_HUB_OFFLINE"] = "1"

import chromadb
from chromadb.utils import embedding_functions
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

load_dotenv()

## CONFIG

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHROMA_PATH = os.getenv("CHROMA_PATH")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")
COLLECTION_PRODUCT = os.getenv("PRODUCTS_CSV")
COLLECTION_FAQ = os.getenv("FAQ_CSV")
MODEL = SentenceTransformer(EMBEDDING_MODEL)

## CHROMA CLIENT

def get_client():
    """Return the ChromaDB client"""
    return chromadb.PersistentClient(path=CHROMA_PATH)

def get_encoder():
    """Return the embedding function using SentenceTransformer"""
    return SentenceTransformer(EMBEDDING_MODEL)

def get_collection(name: str):
    """Return the collection with the given name"""
    client = get_client()
    try:
        return client.get_collection(name=name)
    except Exception as e:
        print(f"[{name}] collection not found in {CHROMA_PATH}. Run the embedding script first to create it. Error: {e}")

def encode_query(query:str):
    """Encode a query into an embedding vector"""
    return MODEL.encode(query).tolist()

## MAIN FUNCTIONS

def retrieve_products(query: str, n_results: int = 5, min_similarity: float = 0.5):
    collection = get_collection("products")

    results = collection.query(
        query_embeddings=[encode_query(query)],
        n_results=n_results,
        include=["documents", "metadatas", "distances"]
    )

    products = []
    if results and results["documents"] and results["metadatas"]:
        for i, metadata in enumerate(results["metadatas"][0]):
            similarity = 1 - results["distances"][0][i]
            products.append({
                "metadata": metadata,
                "document": results["documents"][0][i],
                "distance": results["distances"][0][i],
                "similarity": round(similarity, 3)
            })
    
    return products

def retrieve_faq(query: str, n_results: int =2, min_similarity: float = 0.5):
    collection = get_collection("faq")

    results = collection.query(
        query_embeddings=[encode_query(query)],
        n_results=n_results,
        include=["documents", "metadatas", "distances"],
    )

    faqs = []
    if results and results["documents"] and results["metadatas"]:
        for i, metadata in enumerate(results["documents"][0]):
            similarity = 1 - results["distances"][0][i]
            faqs.append({
                "metadata": metadata,
                "document": results["documents"][0][i],
                "distance": results["distances"][0][i],
                "similarity": round(similarity, 3)
            })

    return faqs

## LLM FORMATING

def build_rag_context(products: list, faqs: list):
    """
    Assembles the RAG context to be injected into the LLM's system prompt.
    Directly uses the 'document' fields that were formatted during ingestion.
    """

    parts = []

    if products:
        parts.append("=== PRODUITS DU CATALOGUE CASTORAMA ===")
        for p in products:
            parts.append(p["document"])
            parts.append("---")

    if faqs:
        parts.append("=== INFORMATIONS TECHNIQUES ===")
        for f in faqs:
            parts.append(f["document"])
            parts.append("---")

    return "\n".join(parts) if parts else ""


# print(build_rag_context(retrieve_products("Douchette", n_results=10), retrieve_faq("Douchette", n_results=2)))
# print(retrieve_products("Paroi de douche", n_results=2))
# print(retrieve_faq("Quelle est la garantie sur les produits?", n_results=2))