import json
import pickle
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

print("Step 2: Search engine ban raha hai...")

with open("raw_schemes.json", "r", encoding="utf-8") as f:
    schemes = json.load(f)
print(f"{len(schemes)} schemes load ho gayi!")

print("Embedding model load ho raha hai...")
model = SentenceTransformer("all-MiniLM-L6-v2")

print("Har scheme ko numbers mein badal raha hoon...")
texts = [s["searchable_text"] for s in schemes]
embeddings = model.encode(texts, show_progress_bar=True)

dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))

faiss.write_index(index, "schemes.index")

with open("schemes_data.pkl", "wb") as f:
    pickle.dump(schemes, f)

print("\nSearch engine ready!")
print(f"Index file bani: schemes.index")
print(f"Data file bani: schemes_data.pkl")

print("\nTest kar raha hoon...")
query = "scheme for farmers"
query_vector = model.encode([query])
distances, indices = index.search(np.array(query_vector), 3)

print(f"\nQuery: '{query}'")
print("Top 3 results:")
for i, idx in enumerate(indices[0]):
    print(f"  {i+1}. {schemes[idx]['name']}")
