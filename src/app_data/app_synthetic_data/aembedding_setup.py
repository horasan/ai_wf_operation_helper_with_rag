# embedding_setup.py
from sentence_transformers import SentenceTransformer
import chromadb

# -----------------------------------------
# Load Nomic embedding model
# -----------------------------------------
model = SentenceTransformer(
    "nomic-ai/nomic-embed-text-v1",
    trust_remote_code=True
)

def embed_fn(texts):
    return model.encode(texts).tolist()

# -----------------------------------------
# Connect to Chroma (NO embedding_function)
# -----------------------------------------
client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_or_create_collection(
    name="batch_errors",
    embedding_function=None  # IMPORTANT
)
