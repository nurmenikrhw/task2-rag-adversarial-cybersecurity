def build_context(results, intent, max_chars=3000):
    """
    Build context text for LLM from retrieved documents
    Limit context length to avoid token overflow
    """
    filtered = []

    for doc in results:
        if doc["source"] == intent:
            filtered.append(doc["text"])

    if not filtered:
        return "No relevant context found."

    context = "\n\n".join(filtered)

    # HARD LIMIT CONTEXT LENGTH
    if len(context) > max_chars:
        context = context[:max_chars]

    return context

def build_context(docs, intent, max_docs=3, max_chars=1500):
    filtered = []

    for d in docs:
        if d.get("source") == intent:
            filtered.append(d["text"])

        if len(filtered) >= max_docs:
            break

    context = "\n\n".join(filtered)
    return context[:max_chars]

