import re


def extract_cve_id(query: str):
    """
    Extract CVE-ID from query (e.g. CVE-2023-12345)
    """
    match = re.search(r"(CVE-\d{4}-\d+)", query, re.IGNORECASE)
    if match:
        return match.group(1).upper()
    return None


def retrieve(query, index, docs, embed_model, top_k=5):
    q_emb = embed_model.encode([query])
    _, idx = index.search(q_emb, top_k)

    return [docs[i] for i in idx[0]]
