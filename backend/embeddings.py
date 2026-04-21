import json
import pandas as pd
import chromadb
from sentence_transformers import SentenceTransformer
from typing import TypedDict
import hashlib
import os
import dotenv

dotenv.load_dotenv()

EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")
CHROMA_PATH = os.getenv("CHROMA_PATH")
PRODUCTS_CSV = os.getenv("PRODUCTS_CSV")
FAQ_CSV = os.getenv("FAQ_CSV")

model = SentenceTransformer(EMBEDDING_MODEL)
client = chromadb.PersistentClient(path=CHROMA_PATH) 

class Chunk(TypedDict):
    id: str
    document: str
    metadata: dict


def _index_collection(chunks: list[Chunk], collection_name: str) -> None:
    """Index chunks into the specified collection, skipping already indexed ids."""
    if not chunks:
        print(f"No chunks to index for collection '{collection_name}'.")
        return

    collection = client.get_or_create_collection(name=collection_name)

    documents = [c["document"] for c in chunks]
    try:
        embeddings = model.encode(documents, batch_size=64).tolist()
    except Exception as e:
        print(f"[ERROR] Failed to encode chunks: {e}")
        return

    BATCH_SIZE = 4000  # Batch size for upserting to avoid memory issues

    for i in range(0, len(chunks), BATCH_SIZE):
        batch_chunks = chunks[i:i + BATCH_SIZE]

        try:
            collection.upsert(
                ids=[c["id"] for c in batch_chunks],
                embeddings=embeddings[i:i + BATCH_SIZE],
                documents=[c["document"] for c in batch_chunks],
                metadatas=[c.get("metadata") for c in batch_chunks],
            )
        except Exception as e:
            print(f"Error occurred while upserting chunks into collection '{collection_name}': {e}")
    print(f"Successfully indexed {len(chunks)} chunks into collection '{collection_name}'.")


def _get_products(csv_path: str) -> list[Chunk]:
    """Load products from CSV and format as chunks."""
    df = pd.read_csv(csv_path, encoding="utf-8")
    df = df.fillna("")

    chunks = []

    for row in df.to_dict(orient="records"):

        specs_data = row.get("all_specs", "")

        if not specs_data or specs_data.strip() == "":
            specs = {}
        else:
            specs = json.loads(specs_data)

        lines = [
            f"Nom: {row['product_name']}",
            f"Catégorie: {row['category']}",
            f"Prix: {row.get('price', 'N/A')} €",
            "Spécifications:",
            "\n".join(f"{k}: {v}" for k, v in specs.items())
        ]
        document = "\n".join(lines)

        metadata = {
            "name": row["product_name"],
            "reference": row["reference"],
            "type_article": row["type_article"],
            "price": float(row["price"]) if row["price"] else None,
            "category": row["category"],
            "marque": row["marque"],
            "product_url": row["product_url"],
            "image_url": row["image_url"]
        }

        chunks.append({
            "id": str(row["reference"]),
            "document": document.strip(),
            "metadata": metadata
        })

    return chunks


def _get_faq(csv_path: str) -> list[Chunk]:
    """Load FAQ from CSV and format as chunks."""
    df = pd.read_csv(csv_path, encoding="utf-8")

    chunks = []

    for row in df.to_dict(orient="records"):
        document = f"Question: {row['question']} | Answer: {row['answer']}"

        chunks.append({
            "id": hashlib.md5(row["question"].encode()).hexdigest(), # Unique ID based on question hash
            "document": document.strip(),
            "metadata": {"type":"faq"}
        })

    return chunks


# Run ------------------------------------------------------------

if __name__ == "__main__":
    products = _get_products(PRODUCTS_CSV)
    faq = _get_faq(FAQ_CSV)
    _index_collection(products, "products")
    _index_collection(faq, "faq")
    print("Indexing completed")