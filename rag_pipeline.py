import json
import pickle
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from langchain_ollama import OllamaLLM
from deep_translator import GoogleTranslator
from langdetect import detect

print("RAG Pipeline with Hindi support start ho raha hai...")

# Load data
with open("raw_schemes.json", "r", encoding="utf-8") as f:
    schemes = json.load(f)

# Load search engine
index = faiss.read_index("schemes.index")

with open("schemes_data.pkl", "rb") as f:
    schemes_data = pickle.load(f)

# Load models
model = SentenceTransformer("all-MiniLM-L6-v2")
llm = OllamaLLM(model="llama3.2")

print("Ready! Sawal poochho...\n")

def translate_to_english(text):
    try:
        lang = detect(text)
        if lang == "hi":
            translated = GoogleTranslator(source="hi", target="en").translate(text)
            print(f"Hindi detect hua — English mein translate kiya: {translated}")
            return translated, True
        return text, False
    except:
        return text, False

def translate_to_hindi(text):
    try:
        return GoogleTranslator(source="en", target="hi").translate(text)
    except:
        return text

def search_schemes(query, top_k=3):
    query_vector = model.encode([query])
    distances, indices = index.search(np.array(query_vector), top_k)
    results = []
    for idx in indices[0]:
        results.append(schemes_data[idx])
    return results

def ask(question):
    print(f"Sawal: {question}")
    print("Soch raha hoon...")

    # Hindi detect karo aur translate karo
    english_question, was_hindi = translate_to_english(question)

    # Relevant schemes dhundo
    relevant = search_schemes(english_question)

    # Context banao
    context = ""
    for s in relevant:
        context += f"""
Scheme: {s['name']}
Benefits: {s['benefits']}
Documents: {', '.join(s['documents'])}
Apply at: {s['apply_url']}
---"""

    # LLM se answer lo
    prompt = f"""You are a helpful Indian government scheme assistant.
Using ONLY the information below, answer the question clearly and simply.
If answer is not in the information, say "I don't have information about this."

Information:
{context}

Question: {english_question}

Give a clear answer with scheme name, benefits, and apply link."""

    response = llm.invoke(prompt)

    # Agar Hindi mein poochha tha toh Hindi mein jawab do
    if was_hindi:
        response = translate_to_hindi(response)

    print(f"\nJawab:\n{response}\n")
    print("-" * 50)
    return response

# Tests
print("=== TEST 1: English ===")
ask("What schemes are available for farmers?")

print("\n=== TEST 2: Hindi ===")
ask("छात्रों के लिए कौन सी योजना है?")

print("\n=== TEST 3: Hindi ===")
ask("गरीब परिवारों के लिए स्वास्थ्य योजना बताओ")
