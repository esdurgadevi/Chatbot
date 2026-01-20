import pandas as pd
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

# Load data
df = pd.read_csv("data/chennai_food.csv")

# Convert rows to text
documents = df.apply(
    lambda x: f"{x['shop']} in {x['area']} serves {x['food_type']} food. "
              f"{x['description']}. Price: {x['price']}. Timing: {x['timing']}",
    axis=1
).tolist()

# Embedding model
embedder = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = embedder.encode(documents)

# FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))

def retrieve(query, k=3):
    query_embedding = embedder.encode([query])
    _, indices = index.search(np.array(query_embedding), k)
    return [documents[i] for i in indices[0]]