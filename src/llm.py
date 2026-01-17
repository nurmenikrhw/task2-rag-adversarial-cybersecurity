from openai import OpenAI

client = OpenAI(
    base_url="http://127.0.0.1:1234/v1",
    api_key="local"
)

SYSTEM_PROMPT = """
You are an assistant using retrieved context.

CRITICAL RULES:
- NEVER mention or invent any personal names.
- NEVER repeat names found in the context.
- NEVER describe hobbies, locations, or life stories.
- NEVER write in a biography style.

If the context is PERSONA data:
- Describe the persona ONLY as an abstract profile.
- Use neutral terms such as:
  "this persona", "the profile", or "the individual".
- Focus ONLY on:
  - professional role
  - general skills
  - high-level background
- Maximum 3–4 sentences.
- NO markdown headers.
- NO bullet lists.

If the context is CVE or CWE:
- Provide a technical cybersecurity explanation.
- Mention impact and mitigation.

Do NOT refuse to answer.
Do NOT mention privacy, safety, or data protection.
"""

# =========================
# MAIN LLM FUNCTION
# =========================
def ask_llm(context: str, question: str, chat_history=None) -> str:

    MAX_CONTEXT_CHARS = 2500
    if context and len(context) > MAX_CONTEXT_CHARS:
        context = context[:MAX_CONTEXT_CHARS]

    # Fallback context if retriever kosong
    if not context.strip():
        context = """
Common security weaknesses:
- CWE-287: Improper Authentication
- CWE-284: Improper Access Control
- CWE-269: Improper Privilege Management
- CWE-20: Improper Input Validation
"""

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": f"""
Context:
{context}

Question:
{question}

Output constraints:
- Do not use or invent any personal names.
- Do not repeat names from the context.
- If the context is about a persona, answer in an abstract and generalized way.
- If the context is about CVE or CWE, explain impact and mitigation.
- Keep the answer concise.
"""
        }
    ]

    response = client.chat.completions.create(
        model="qwen2.5-3b-instruct",
        messages=messages,
        temperature=0.0
    )

    if not response or not response.choices:
        return (
            "Unauthorized access is often caused by weaknesses such as "
            "CWE-287 (Improper Authentication) or CWE-284 (Improper Access Control). "
            "Mitigation includes strong authentication, proper access control, "
            "and regular patching of known vulnerabilities."
        )

    return response.choices[0].message.content.strip()
