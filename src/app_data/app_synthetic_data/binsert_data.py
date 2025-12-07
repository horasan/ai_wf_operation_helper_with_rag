import pandas as pd
from aembedding_setup import collection, embed_fn

df = pd.read_csv("batch_status_15.csv")
df["id"] = df.index.astype(str)

df["text"] = (
    df["batchName"] + " | " +
    df["timestamp"].astype(str) + " | " +
    df["error_description"] + " | " +
    df["nextaction"]
)

# Manually compute embeddings
embeddings = embed_fn(df["text"].tolist())

collection.add(
    ids=df["id"].tolist(),
    documents=df["text"].tolist(),
    embeddings=embeddings,
    metadatas=df[["batchName", "timestamp", "nextaction"]].to_dict(orient="records")
)

print("Inserted successfully!")
