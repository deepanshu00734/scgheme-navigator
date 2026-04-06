from sentence_transformers import SentenceTransformer
from deep_translator import GoogleTranslator
from langdetect import detect

print("Step 1: Libraries check...")
model = SentenceTransformer("all-MiniLM-L6-v2")
print("Embedding model: OK")

text = "PM Kisan scheme for farmers"
vector = model.encode(text)
print(f"Embedding test: OK — {len(vector)} dimensions")

hindi = "मुझे खेती के लिए मदद चाहिए"
lang = detect(hindi)
print(f"Language detect: {lang} — OK")

translated = GoogleTranslator(source="hi", target="en").translate(hindi)
print(f"Translation: {translated}")

print("\nSab kuch sahi hai! Project banane ke liye ready ho!")