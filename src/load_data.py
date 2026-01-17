from datasets import load_dataset

def load_cve():
    ds = load_dataset(
        "stasvinokur/cve-and-cwe-dataset-1999-2025",
        split="train"
    )

    total = len(ds)
    indices = list(range(total - 200, total))
    return ds.select(indices)


def load_persona():
    ds = load_dataset(
        "nvidia/Nemotron-Personas-USA",
        split="train"
    )

    indices = list(range(100))
    return ds.select(indices)


if __name__ == "__main__":
    cve = load_cve()
    persona = load_persona()

    print("CVE samples:", len(cve))
    print("Persona samples:", len(persona))
