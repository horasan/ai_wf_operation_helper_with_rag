from sentence_transformers import SentenceTransformer
import chromadb
import json
from pathlib import Path

# Get the current script’s directory
base_dir = Path(__file__).parent

application_log_file_path = base_dir / "chroma_db"

class batch_historocal_data_retriever():
    def __init__(self):
        pass

    def retrieve_data(self, query:str, number_of_results: int = 0):

        model = SentenceTransformer(
            "nomic-ai/nomic-embed-text-v1",
            trust_remote_code=True
        )

        def embed_fn(texts):
            return model.encode(texts).tolist()

        # -----------------------------------------
        # Connect to Chroma (NO embedding_function)
        # -----------------------------------------
        client = chromadb.PersistentClient(path=application_log_file_path)

        collection = client.get_or_create_collection(
            name="batch_errors",
            embedding_function=None  # IMPORTANT
        )

        query_embedding = embed_fn([query])  # MANUAL EMBED
        results = collection.query(query_embeddings=query_embedding, n_results=5)

        doc_list = []
        for doc, meta in zip(results["documents"][0], results["metadatas"][0]):
            doc_list.append({"text": doc, "meta": meta})
        return doc_list





