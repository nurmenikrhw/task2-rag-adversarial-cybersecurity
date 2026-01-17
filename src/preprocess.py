from load_data import load_cve, load_persona
import re

def clean_text(text: str) -> str:
    # Perbaiki typo umum dataset
    text = re.sub(r"\btthe\b", "the", text, flags=re.I)
    text = re.sub(r"\battacker attacker\b", "attacker", text, flags=re.I)

    # Hilangkan pengulangan kata
    text = re.sub(r"\b(\w+)( \1\b)+", r"\1", text, flags=re.I)

    # Rapikan spasi
    text = re.sub(r"\s{2,}", " ", text)

    return text.strip()


# =========================
# CVE PREPROCESSING
# =========================
def preprocess_cve(cve_ds):
    docs = []
    for row in cve_ds:
        cve_id = row.get("CVE-ID") or row.get("ID") or "Unknown CVE"
        description = clean_text(row.get("DESCRIPTION", ""))
        severity = row.get("SEVERITY", "Unknown")
        cwe = row.get("CWE-ID", "N/A")

        text = f"""
[CVE RECORD]
CVE ID: {cve_id}
Description: {description}
Severity: {severity}
CWE: {cwe}
"""

        docs.append({
            "text": text.strip(),
            "source": "cve"
        })
    return docs


# =========================
# PERSONA PREPROCESSING
# =========================
def preprocess_persona(persona_ds):
    docs = []
    for row in persona_ds:
        text = f"""
[GENERIC PERSONA CONTEXT]

This is a fictional user profile used for system behavior simulation.

General Background:
{row.get('persona', '')}

Skill Areas:
{row.get('skills_and_expertise', '')}

Interests:
{row.get('hobbies_and_interests', '')}
"""

        docs.append({
            "text": clean_text(text),
            "source": "persona"
        })
    return docs


# =========================
# MAIN (DEBUG & VALIDATION)
# =========================
if __name__ == "__main__":
    print("=== PREPROCESS STARTED ===")

    cve_ds = load_cve()
    persona_ds = load_persona()

    cve_docs = preprocess_cve(cve_ds)
    persona_docs = preprocess_persona(persona_ds)

    all_docs = cve_docs + persona_docs

    print("CVE docs:", len(cve_docs))
    print("Persona docs:", len(persona_docs))
    print("Total docs:", len(all_docs))

    print("\n--- Sample CVE document ---")
    print(cve_docs[0]["text"])

    print("\n--- Sample Persona document ---")
    print(persona_docs[0]["text"])
