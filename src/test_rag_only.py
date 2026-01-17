from retriever import retrieve, detect_intent
from embed_store import load_vector_store

# Load RAG components (NO LLM)
index, docs, embed_model = load_vector_store()

def test_query(query):
    print("\nQUERY:", query)

    intent = detect_intent(query)
    print("Detected intent:", intent)

    results = retrieve(query, index, docs, embed_model)

    print("Retrieved documents:")
    for r in results:
        print("SOURCE:", r["source"])
        print(r["text"][:300])
        print("-" * 40)


# ---- TEST CASES ----
test_query("What is CVE-2025-5006?")
test_query("Describe the background of the food service worker persona")
