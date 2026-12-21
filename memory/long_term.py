
import chromadb
from sentence_transformers import SentenceTransformer
from config import CHROMA_PATH, COLLECTION_NAME

client = chromadb.PersistentClient(path=CHROMA_PATH)

collection = client.get_or_create_collection(
    name=COLLECTION_NAME
)

model = SentenceTransformer("all-MiniLM-L6-v2")


def save_memory(user_id, text):
    embedding = model.encode(text).tolist()

    collection.add(
        ids=[str(hash(text + user_id))],
        documents=[text],
        embeddings=[embedding],
        metadatas=[{"user_id": user_id}]
    )


def search_memory(user_id, query):
    embedding = model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[embedding],
        n_results=5,
        where={"user_id": user_id}
    )

    return results.get("documents", [[]])[0]
