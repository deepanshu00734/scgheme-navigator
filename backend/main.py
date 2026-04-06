from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
import pickle
from pathlib import Path
from typing import Any
import numpy as np
from sentence_transformers import SentenceTransformer
from deep_translator import GoogleTranslator
from langdetect import detect

try:
    import faiss  # type: ignore
except Exception:
    faiss = None  # type: ignore

try:
    from langchain_ollama import OllamaLLM  # type: ignore
except Exception:
    OllamaLLM = None  # type: ignore

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    # In production, set an explicit origin (e.g. your Render static site URL)
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

ROOT_DIR = Path(__file__).resolve().parents[1]
RAW_SCHEMES_PATH = ROOT_DIR / "raw_schemes.json"
FAISS_INDEX_PATH = ROOT_DIR / "schemes.index"
SCHEMES_DATA_PATH = ROOT_DIR / "schemes_data.pkl"


def _safe_load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def _format_scheme_brief(s: dict) -> str:
    name = s.get("name", "Unknown scheme")
    benefits = s.get("benefits", "")
    documents = s.get("documents", [])
    apply_url = s.get("apply_url", "")
    return (
        f"Scheme: {name}\n"
        f"Benefits: {benefits}\n"
        f"Documents: {', '.join(documents) if isinstance(documents, list) else documents}\n"
        f"Apply at: {apply_url}"
    )


print("Loading data/models...")
schemes = _safe_load_json(RAW_SCHEMES_PATH) if RAW_SCHEMES_PATH.exists() else []

# Optional artifacts: if missing, we fall back to JSON-only search.
schemes_data = None
if SCHEMES_DATA_PATH.exists():
    with SCHEMES_DATA_PATH.open("rb") as f:
        schemes_data = pickle.load(f)

index = None
if faiss is not None and FAISS_INDEX_PATH.exists():
    index = faiss.read_index(str(FAISS_INDEX_PATH))

embed_model = SentenceTransformer("all-MiniLM-L6-v2")

llm = None
if OllamaLLM is not None:
    # Render doesn't ship Ollama; keep optional for local/dev.
    try:
        llm = OllamaLLM(model="llama3.2")
    except Exception:
        llm = None

print("Backend ready.")

# Request models
class ChatRequest(BaseModel):
    question: str
    user_profile: dict = {}

class ProfileRequest(BaseModel):
    user_profile: dict

# Helper functions
def translate_to_english(text):
    try:
        lang = detect(text)
        if lang == "hi":
            translated = GoogleTranslator(source="hi", target="en").translate(text)
            return translated, True
        return text, False
    except:
        return text, False

def translate_to_hindi(text):
    try:
        return GoogleTranslator(source="en", target="hi").translate(text)
    except:
        return text

def search_schemes(query, user_profile={}, top_k=3):
    # Preferred: FAISS index + preprocessed data
    if index is not None and schemes_data is not None:
        query_vector = embed_model.encode([query])
        distances, indices = index.search(np.array(query_vector), top_k + 3)
        results = []
        for idx in indices[0]:
            s = schemes_data[idx]
            if user_profile.get("state") and s.get("state") != "all":
                if s.get("state") != user_profile["state"]:
                    continue
            if user_profile.get("age") and s.get("eligibility", {}).get("min_age", 0) > user_profile["age"]:
                continue
            results.append(s)
            if len(results) == top_k:
                break
        return results if results else [schemes_data[i] for i in indices[0][:top_k]]

    # Fallback: compute similarities over raw JSON.
    if not schemes:
        return []
    query_vec = embed_model.encode([query])[0]
    cand_texts = [
        f"{s.get('name','')} {s.get('benefits','')} {s.get('description','')}".strip()
        for s in schemes
    ]
    cand_vecs = embed_model.encode(cand_texts)
    # cosine similarity
    denom = (np.linalg.norm(cand_vecs, axis=1) * (np.linalg.norm(query_vec) + 1e-9)) + 1e-9
    sims = (cand_vecs @ query_vec) / denom
    ranked = np.argsort(-sims)[: max(top_k * 3, top_k)]

    results = []
    for i in ranked:
        s = schemes[i]
        if user_profile.get("state") and s.get("state") not in ("all", user_profile["state"]):
            continue
        min_age = s.get("eligibility", {}).get("min_age", 0)
        if user_profile.get("age") and min_age > user_profile["age"]:
            continue
        results.append(s)
        if len(results) == top_k:
            break
    return results

# Routes
@app.get("/")
def root():
    return {"message": "Scheme Navigator API chal raha hai!"}

@app.get("/api/schemes")
def get_schemes(category: str = None, state: str = None):
    filtered = schemes
    if state and state != "all":
        filtered = [s for s in filtered if s["state"] == state or s["state"] == "all"]
    return {"schemes": filtered, "total": len(filtered)}

@app.get("/api/schemes/{scheme_id}")
def get_scheme(scheme_id: str):
    for s in schemes:
        if s["id"] == scheme_id:
            return s
    return {"error": "Scheme nahi mili"}

@app.post("/api/chat")
def chat(req: ChatRequest):
    english_q, was_hindi = translate_to_english(req.question)
    relevant = search_schemes(english_q, req.user_profile)

    context = ""
    for s in relevant:
        context += f"""
Scheme: {s['name']}
Benefits: {s['benefits']}
Documents: {', '.join(s['documents'])}
Apply at: {s['apply_url']}
---"""

    prompt = f"""You are a helpful Indian government scheme assistant.
Using ONLY the information below, answer clearly.
If answer not found, say "I don't have information about this."

Information:
{context}

Question: {english_q}

Give a clear answer with scheme name, benefits, documents needed, and apply link."""

    if llm is not None:
        response = llm.invoke(prompt)
    else:
        # Safe fallback for hosted deployments without Ollama.
        if not relevant:
            response = "I don't have information about this."
        else:
            response = "Here are the most relevant schemes:\n\n" + "\n\n---\n\n".join(
                _format_scheme_brief(s) for s in relevant
            )

    if was_hindi:
        response = translate_to_hindi(response)

    scheme_ids = [s["id"] for s in relevant]
    return {
        "answer": response,
        "schemes": scheme_ids,
        "was_hindi": was_hindi
    }

@app.post("/api/eligible")
def get_eligible(req: ProfileRequest):
    profile = req.user_profile
    eligible = []
    for s in schemes:
        if s["state"] != "all" and s["state"] != profile.get("state", "all"):
            continue
        if s["eligibility"]["min_age"] > profile.get("age", 18):
            continue
        if s["eligibility"]["max_age"] < profile.get("age", 18):
            continue
        if profile.get("income") and s["eligibility"]["income_max"]:
            if profile["income"] > s["eligibility"]["income_max"]:
                continue
        eligible.append(s)
    return {"eligible_schemes": eligible, "total": len(eligible)}
