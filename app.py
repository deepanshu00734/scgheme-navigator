import streamlit as st
import json
import pickle
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from langchain_ollama import OllamaLLM
from deep_translator import GoogleTranslator
from langdetect import detect

st.set_page_config(
    page_title="Scheme Navigator",
    page_icon="🇮🇳",
    layout="wide"
)

st.title("🇮🇳 Government Scheme Navigator")
st.caption("Hindi ya English mein poochho — sahi scheme batayenge!")

# Sidebar — User Profile
st.sidebar.title("Aapki Jankari")
st.sidebar.caption("Yeh bharo taaki sahi schemes mile")

name = st.sidebar.text_input("Aapka Naam", "Ramesh")
age = st.sidebar.number_input("Umar", min_value=1, max_value=100, value=30)
occupation = st.sidebar.selectbox(
    "Peshaa",
    ["farmer", "student", "small business", "any"]
)
category = st.sidebar.selectbox(
    "Category",
    ["general", "sc", "st", "obc"]
)
state = st.sidebar.selectbox(
    "State",
    ["all", "Madhya Pradesh", "Maharashtra", "Uttar Pradesh"]
)
income = st.sidebar.number_input(
    "Salana Aay (Rs)",
    min_value=0,
    max_value=10000000,
    value=200000,
    step=10000
)

user_profile = {
    "name": name,
    "age": age,
    "occupation": occupation,
    "category": category,
    "state": state,
    "income": income
}

# Load models — ek baar
@st.cache_resource
def load_models():
    with open("raw_schemes.json", "r", encoding="utf-8") as f:
        schemes = json.load(f)
    index = faiss.read_index("schemes.index")
    with open("schemes_data.pkl", "rb") as f:
        schemes_data = pickle.load(f)
    model = SentenceTransformer("all-MiniLM-L6-v2")
    llm = OllamaLLM(model="llama3.2")
    return schemes, index, schemes_data, model, llm

schemes, index, schemes_data, embed_model, llm = load_models()

# Helper functions
def translate_to_english(text):
    try:
        lang = detect(text)
        if lang == "hi":
            return GoogleTranslator(source="hi", target="en").translate(text), True
        return text, False
    except:
        return text, False

def translate_to_hindi(text):
    try:
        return GoogleTranslator(source="en", target="hi").translate(text)
    except:
        return text

def search_schemes(query, top_k=3):
    query_vector = embed_model.encode([query])
    distances, indices = index.search(np.array(query_vector), top_k)
    results = []
    for idx in indices[0]:
        s = schemes_data[idx]
        # Eligibility filter
        if s["state"] != "all" and s["state"] != user_profile["state"]:
            continue
        if s["eligibility"]["min_age"] > user_profile["age"]:
            continue
        results.append(s)
    return results if results else [schemes_data[i] for i in indices[0]]

def ask(question):
    english_q, was_hindi = translate_to_english(question)
    relevant = search_schemes(english_q)

    context = ""
    for s in relevant:
        context += f"""
Scheme: {s['name']}
Benefits: {s['benefits']}
Documents: {', '.join(s['documents'])}
Apply at: {s['apply_url']}
---"""

    prompt = f"""You are a helpful Indian government scheme assistant.
User profile: Age={user_profile['age']}, Occupation={user_profile['occupation']}, State={user_profile['state']}
Using ONLY the information below, answer clearly.
If answer not found, say "I don't have information about this."

Information:
{context}

Question: {english_q}

Give a clear answer with scheme name, benefits, documents needed, and apply link."""

    response = llm.invoke(prompt)

    if was_hindi:
        response = translate_to_hindi(response)

    return response

# Chat UI
if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({
        "role": "assistant",
        "content": f"Namaste {name} ji! 🙏 Main aapko sarkari yojanaon ke baare mein bataunga. Hindi ya English mein poochh sakte hain!"
    })

# Previous messages dikhao
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# User input
if prompt := st.chat_input("Yahan likho — Hindi ya English mein..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Soch raha hoon..."):
            response = ask(prompt)
        st.write(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
