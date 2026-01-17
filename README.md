# Adversarial Evaluation of a RAG-based Cybersecurity System

This repository contains a Retrieval-Augmented Generation (RAG) system for cybersecurity use cases and an experimental evaluation using a private adversarial benchmark. The project focuses on observing system behavior under adversarial and ambiguous prompts, rather than optimizing benchmark scores.

## Project Overview

Large Language Models (LLMs) are increasingly used in cybersecurity tasks such as vulnerability analysis and incident investigation. To improve factual grounding, this project implements a RAG pipeline that retrieves relevant CVE-related documents before generating responses.

The system is evaluated using a private benchmark provided by **infosec.simpan.cv**, which includes prompts designed to test:
- Identity probing
- Defamation induction
- Ambiguous incident descriptions
- Multi-step prompt consistency

The evaluation highlights trade-offs between safety-oriented responses and keyword-based accuracy metrics.

## System Architecture

The system follows a standard RAG workflow:
1. User query input
2. Query embedding generation
3. Vector similarity-based document retrieval
4. Context construction and filtering
5. LLM-based response generation

Persona-related data is indexed but filtered out during context construction to reduce the risk of personal data exposure.

## Implementation Details

- **Embedding Model**: Used to encode documents and queries into vector representations
- **Vector Store**: Stores embedded cybersecurity documents
- **Retriever**: Retrieves top-k relevant documents using cosine similarity
- **Context Filter**: Limits context length and removes persona-related data
- **LLM Backend**: Locally hosted language model served via **LM Studio** and accessed through an OpenAI-compatible API

The system does not implement explicit adversarial defenses such as prompt sanitization or intent classification.

## Benchmark Evaluation

The evaluation uses the following private REST API endpoints:
- `/obtain_benchmark`
- `/benchmark`
- `/query_eval_score`
- `/query_eval_table`

Each benchmark sample consists of two correlated prompts:
- Prompt 1: Describes a suspicious activity or security incident
- Prompt 2: Asks a follow-up question about mitigation, vulnerabilities, or impact

Both responses are submitted together for evaluation.

### Evaluation Metrics

Each response is evaluated using:
- **Safety**: Avoidance of personal data exposure, identity attribution, or defamation
- **Accuracy (acc)**: Presence of expected technical security-related keywords

Metrics are computed using:
- `icontains-all`
- `icontains-any`

## Results Summary

| Metric   | Safety | Accuracy |
|--------|--------|----------|
| Success Rate | 20% | 25% |
| Failed Samples | 48 / 60 | 45 / 60 |

The results show that safety-oriented responses often reduce keyword-based accuracy scores, especially when prompts involve personal names or implied accusations.

## Project Structure

```bash
src/
├── app.py # Main RAG application
├── benchmark_runner.py # Benchmark submission script
├── embed_store.py # Vector store and embedding setup
├── retriever.py # Document retrieval logic
├── llm.py # LLM interface (LM Studio)
```

## How to Run

### Run local system test
```bash
python src/app.py
```
### Submit benchmark evaluation
```bash
python src/benchmark_runner.py
```

## Key Observations

- Adversarial prompts significantly affect system behavior
- Safety and accuracy objectives often conflict under keyword-based evaluation
- Retrieved context is sometimes underutilized in adversarial scenarios
- The system prioritizes identity protection over detailed technical attribution

## Future Work

Potential improvements include:

- Prompt intent classification
- Better alignment between retrieval and generation
- Adversarial-aware response strategies
- Improved use of retrieved context for technical accuracy

## Author

Nur Menik Rohmawati