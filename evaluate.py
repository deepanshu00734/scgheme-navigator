import json
import pickle
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from collections import defaultdict

print("Evaluation shuru ho rahi hai...")
print("=" * 50)

# Load data
with open("raw_schemes.json", "r", encoding="utf-8") as f:
    schemes = json.load(f)

index = faiss.read_index("schemes.index")

with open("schemes_data.pkl", "rb") as f:
    schemes_data = pickle.load(f)

model = SentenceTransformer("all-MiniLM-L6-v2")

# Test queries with expected schemes
test_queries = [
    {
        "query": "scheme for farmers agriculture",
        "expected": ["supply-of-agriculture-machineries-scheme", "scheme-to-provide-financial-assistance-to-farmers-for-purcha", "financial-assistance-scheme-for-purchase-of-agricultural-lan"]
    },
    {
        "query": "scholarship for students education",
        "expected": ["post-matric-scholarship-students-with-disabilities", "national-overseas-scholarship-for-students-with-disabilities", "scholarship-to-sc-students-studying-in-selected-schools-unde"]
    },
    {
        "query": "health insurance poor families",
        "expected": ["chief-minister's-health-insurance-scheme---nagaland", "financial-assistance-to-poor-scheduled-caste-people-sufferin", "financial-assistance-to-persons-suffering-from-rare-diseases"]
    },
    {
        "query": "housing loan subsidy home",
        "expected": ["financial-assistance-as-interest-subsidy-on-home-loan", "interest-subvention-scheme-for-housing-loan-for-regular-stat", "loans-and-advances-for-construction-of-a-house"]
    },
    {
        "query": "business loan entrepreneur startup",
        "expected": ["skill-loan-scheme", "large-sized-multi-purpose-coop.-society-for-interest-free-lo", "small-business-in-service-trading-sector-for-persons-with-di"]
    },
    {
        "query": "girl child education savings",
        "expected": ["chief-minister's-girl-child-protection-scheme-ii", "children-education-allowance", "financial-assistance-for-education-of-children-of-beneficiar"]
    },
    {
        "query": "old age pension elderly",
        "expected": ["indiramma-old-age-pension-(urban)", "pension-to-widows-and-destitute-women-chandigarh", "pension-scheme-to-widow"]
    },
    {
        "query": "free gas connection LPG poor women",
        "expected": ["financial-assistance-for-self-marriage-of-registered-women-w", "amma-two-wheeler-scheme-for-working-women", "assistance-for-purchase-of-aids-appliances"]
    },
    {
        "query": "skill training employment job youth",
        "expected": ["unemployed-youth-employment-generation-programme", "skill-development-for-the-construction-workers", "industrial-skill-development-allowance-to-the-new-employees-"]
    },
    {
        "query": "bank account zero balance poor",
        "expected": ["district-central-cooperative-banks-and-through-its-branches:"]
    },
    {
        "query": "crop insurance natural disaster flood",
        "expected": ["relief-under-natural-calamity---pandemic-period-(pbaocwwb)", "financial-assistance-scheme-for-purchase-of-agricultural-lan"]
    },
    {
        "query": "free food grain ration poor families",
        "expected": ["agricultural-activities-for-persons-with-disabilities", "scheme-for-the-welfare-of-schedule-caste-families-in-fisheri"]
    },
    {
        "query": "pregnant women maternity benefit",
        "expected": ["maternity-benefit-scheme---telangana", "maternity-assistance-scheme--gujarat-labour-welfare-board"]
    },
    {
        "query": "SC ST tribal education scholarship",
        "expected": ["post-matric-scholarship-scheme-for-the-students-belonging-to", "pre-matric-scholarship-for-the-students-of-notified-tribes-a"]
    },
    {
        "query": "small business loan without collateral",
        "expected": ["small-business-in-service-trading-sector-for-persons-with-di", "large-sized-multi-purpose-coop.-society-for-interest-free-lo"]
    },
]

def search(query, top_k=5):
    query_vector = model.encode([query])
    distances, indices = index.search(np.array(query_vector), top_k)
    results = []
    for idx in indices[0]:
        if idx < len(schemes_data):
            results.append(schemes_data[idx]["id"])
    return results

# Calculate metrics
def reciprocal_rank(retrieved, expected):
    for i, r in enumerate(retrieved):
        if r in expected:
            return 1.0 / (i + 1)
    return 0.0

def precision_at_k(retrieved, expected, k=3):
    retrieved_k = retrieved[:k]
    hits = sum(1 for r in retrieved_k if r in expected)
    return hits / k

def recall_at_k(retrieved, expected, k=5):
    retrieved_k = retrieved[:k]
    hits = sum(1 for r in retrieved_k if r in expected)
    return hits / len(expected) if expected else 0

# Run evaluation
print(f"\nTotal test queries: {len(test_queries)}")
print(f"Total schemes in database: {len(schemes)}")
print("\nQuery-wise results:")
print("-" * 50)

mrr_scores = []
p3_scores = []
p5_scores = []
recall_scores = []

for q in test_queries:
    retrieved = search(q["query"], top_k=5)
    
    rr = reciprocal_rank(retrieved, q["expected"])
    p3 = precision_at_k(retrieved, q["expected"], k=3)
    p5 = precision_at_k(retrieved, q["expected"], k=5)
    rec = recall_at_k(retrieved, q["expected"], k=5)
    
    mrr_scores.append(rr)
    p3_scores.append(p3)
    p5_scores.append(p5)
    recall_scores.append(rec)
    
    status = "PASS" if rr > 0 else "MISS"
    print(f"[{status}] {q['query'][:45]}")
    print(f"       Retrieved: {retrieved[:3]}")
    print(f"       Expected:  {q['expected'][:3]}")
    print(f"       RR: {rr:.2f} | P@3: {p3:.2f} | Recall: {rec:.2f}")
    print()

# Final metrics
print("=" * 50)
print("FINAL EVALUATION RESULTS")
print("=" * 50)
mrr = np.mean(mrr_scores)
avg_p3 = np.mean(p3_scores)
avg_p5 = np.mean(p5_scores)
avg_recall = np.mean(recall_scores)

print(f"MRR (Mean Reciprocal Rank):  {mrr:.4f}")
print(f"Precision@3:                 {avg_p3:.4f}")
print(f"Precision@5:                 {avg_p5:.4f}")
print(f"Recall@5:                    {avg_recall:.4f}")
print(f"Hit Rate (RR > 0):           {sum(1 for r in mrr_scores if r > 0)}/{len(mrr_scores)}")

# Baseline comparison - BM25 style keyword matching
print("\n" + "=" * 50)
print("BASELINE vs RAG COMPARISON")
print("=" * 50)

def keyword_search(query, top_k=5):
    query_words = query.lower().split()
    scores = []
    for i, s in enumerate(schemes_data):
        text = s.get("searchable_text", "").lower()
        score = sum(1 for w in query_words if w in text)
        scores.append((score, i))
    scores.sort(reverse=True)
    return [schemes_data[i]["id"] for _, i in scores[:top_k]]

baseline_mrr = []
baseline_p3 = []

for q in test_queries:
    retrieved = keyword_search(q["query"], top_k=5)
    rr = reciprocal_rank(retrieved, q["expected"])
    p3 = precision_at_k(retrieved, q["expected"], k=3)
    baseline_mrr.append(rr)
    baseline_p3.append(p3)

b_mrr = np.mean(baseline_mrr)
b_p3 = np.mean(baseline_p3)

print(f"\n{'Method':<25} {'MRR':<10} {'P@3':<10}")
print("-" * 45)
print(f"{'Keyword (Baseline)':<25} {b_mrr:<10.4f} {b_p3:<10.4f}")
print(f"{'RAG (Our System)':<25} {mrr:<10.4f} {avg_p3:<10.4f}")
improvement_mrr = ((mrr - b_mrr) / b_mrr * 100) if b_mrr > 0 else 0
improvement_p3 = ((avg_p3 - b_p3) / b_p3 * 100) if b_p3 > 0 else 0
print(f"\nImprovement:")
print(f"  MRR:  +{improvement_mrr:.1f}%")
print(f"  P@3:  +{improvement_p3:.1f}%")

# Save results
results = {
    "total_schemes": len(schemes),
    "total_queries": len(test_queries),
    "rag_metrics": {
        "mrr": round(mrr, 4),
        "precision_at_3": round(avg_p3, 4),
        "precision_at_5": round(avg_p5, 4),
        "recall_at_5": round(avg_recall, 4)
    },
    "baseline_metrics": {
        "mrr": round(b_mrr, 4),
        "precision_at_3": round(b_p3, 4)
    },
    "improvement": {
        "mrr_percent": round(improvement_mrr, 1),
        "p3_percent": round(improvement_p3, 1)
    }
}

with open("evaluation_results.json", "w") as f:
    json.dump(results, f, indent=2)

print("\nevaluation_results.json save ho gaya!")
print("HOD ke saamne yeh numbers present karo!")
