import pickle
import faiss
import re
from sentence_transformers import SentenceTransformer
from load_data import load_cve, load_persona
from preprocess import preprocess_cve, preprocess_persona


# ===============================
# PERSONA NORMALIZATION
# ===============================
def normalize_persona_text(text: str) -> str:
    # Remove full names (First Last)
    text = re.sub(
        r"\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+\b",
        "a fictional individual",
        text
    )

    # Remove emails
    text = re.sub(
        r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
        "an email address",
        text
    )

    return text


# ===============================
# BUILD VECTOR STORE
# ===============================
def build_vector_store(
    index_path="data/faiss.index",
    docs_path="data/docs.pkl",
    embed_model_name="all-MiniLM-L6-v2"
):
    # Load datasets
    cve_ds = load_cve()
    persona_ds = load_persona()

    # Preprocess documents
    cve_docs = preprocess_cve(cve_ds)
    persona_docs = preprocess_persona(persona_ds)

    docs = cve_docs + persona_docs
    texts = [d["text"] for d in docs]

    # Load embedding model
    embed_model = SentenceTransformer(embed_model_name)

    embeddings = embed_model.encode(
        texts,
        convert_to_numpy=True,
        show_progress_bar=True
    )

    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)

    faiss.write_index(index, index_path)
    with open(docs_path, "wb") as f:
        pickle.dump(docs, f)

    return index, docs, embed_model

# -------------------------------
# MAIN (BUILD ONLY)
# -------------------------------
if __name__ == "__main__":
    print("=== BUILDING VECTOR DATABASE ===")

    index, docs, _ = build_vector_store()

    print("Total documents indexed:", len(docs))
    print("Vector DB size:", index.ntotal)
