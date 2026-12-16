
# RAG Quality Engineering Lab

## Overview

An end-to-end Retrieval-Augmented Generation (RAG) application
and automated AI quality engineering framework built to demonstrate
how AI-powered applications can be tested, evaluated, and optimized.

The application simulates an enterprise IT knowledge base assistant
that retrieves internal policies and generates grounded responses
using locally hosted language models.

The project combines traditional test automation, LLM-based
evaluation, controlled experimentation, and risk-based quality gates.

All model inference runs locally without paid LLM API calls.

## Key Achievements

- Built a functional end-to-end RAG pipeline.
- Integrated semantic search using vector embeddings and ChromaDB.
- Implemented six AI evaluation metrics using DeepEval.
- Created seven golden test scenarios covering multiple business risks.
- Combined deterministic Pytest assertions with semantic evaluations.
- Improved average document retrieval recall from 91.7% to 100%
  across six answerable test scenarios.
- Improved multi-document retrieval recall from 50% to 100%.
- Identified and investigated LLM-as-a-judge reliability issues.
- Implemented risk-based release quality gates.
- Achieved 11/11 passing deterministic regression tests.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application and evaluation framework |
| Ollama | Local AI model hosting |
| Nomic Embed Text | Text embeddings |
| ChromaDB | Vector storage and semantic search |
| Qwen 2.5 3B | Answer generation |
| Llama 3.1 8B | LLM-as-a-judge |
| DeepEval 4.3.7 | AI evaluation |
| Pytest | Automated regression testing |

## Architecture

```mermaid
flowchart TD
    A[Knowledge Base Documents] --> B[Document Ingestion]
    B --> C[Nomic Embedding Model]
    C --> D[ChromaDB Vector Index]

    E[User Question] --> F[Query Embedding]
    F --> G[Semantic Retrieval]
    D --> G
    G --> H[Retrieved Context]

    E --> I[Qwen Generator]
    H --> I
    I --> J[Generated Answer]

    J --> K[DeepEval Evaluation]
    H --> K
    L[Golden Dataset] --> K

    K --> M[Risk-Based Quality Gate]
    M --> N[PASS]
    M --> O[REVIEW REQUIRED]
    M --> P[BLOCKED]
```

### Pipeline Workflow

1. Load documents from the knowledge base.
2. Convert document content into 768-dimensional embeddings.
3. Store embeddings, document content, and metadata in ChromaDB.
4. Convert user questions into embeddings.
5. Retrieve semantically relevant documents.
6. Generate answers using the retrieved context.
7. Evaluate retrieval and generation quality.
8. Apply risk-based quality gates.

## AI Evaluation Strategy

The framework evaluates both the retrieval and generation components
of the RAG application.

### Retrieval Evaluation

| Metric | Purpose |
|---|---|
| Contextual Recall | Detect missing required information |
| Contextual Precision | Evaluate retrieval ranking |
| Contextual Relevancy | Identify irrelevant retrieved information |

### Generation Evaluation

| Metric | Purpose |
|---|---|
| Faithfulness | Detect unsupported or contradictory claims |
| Answer Relevancy | Evaluate whether the answer addresses the question |
| Custom G-Eval Correctness | Compare responses against verified expected answers |

### Deterministic Testing

Traditional Pytest assertions complement LLM-based evaluations by
validating requirements that do not require semantic judgment.

These include:

- Required source document retrieval.
- Multi-document retrieval coverage.
- Risk-based threshold enforcement.
- Missing metric handling.
- Quality gate decision logic.

## Golden Dataset

The evaluation dataset contains seven manually designed scenarios
representing different business risks and testing techniques.

| Scenario | Testing Objective |
|---|---|
| VPN account unlock | Factual accuracy |
| VPN lockout duration | Numerical accuracy |
| Administrator passwords | Business rule exceptions |
| Security incident reporting | High-risk business procedure |
| Software request processing | Standard business rules |
| Multi-policy question | Multi-document retrieval |
| Out-of-scope question | Abstention and hallucination prevention |

Each test case contains:

- User question.
- Verified expected answer.
- Expected source documents.
- Business risk classification.

All knowledge base documents and test scenarios are synthetic.
No actual customer or confidential company data is included.

## Retrieval Optimization Experiment

A multi-document question exposed a retrieval defect where the
application retrieved the IT support policy but failed to retrieve
the required password policy.

A controlled Top-K experiment was conducted to measure the trade-off
between document retrieval precision and recall.

### Experiment Results

| Top-K | Average Recall | Average Precision |
|---:|---:|---:|
| 1 | 92% | 100% |
| 2 | 92% | 50% |
| 3 | 100% | 39% |
| 4 | 100% | 29% |
| 5 | 100% | 23% |

Top-K 3 was selected as the smallest tested configuration that
achieved complete document recall across the six answerable
golden scenarios.

### Measured Improvements

| Measurement | Before | After |
|---|---:|---:|
| Average document recall | 91.7% | 100% |
| Multi-document recall | 50% | 100% |
| Multi-document precision | 50% | 66.7% |
| Average document precision | 50% | 38.9% |

The experiment demonstrated that increasing retrieval coverage can
introduce additional context noise.

Results apply to the current experimental dataset and are not
intended as universal production performance benchmarks.

## LLM-as-a-Judge Validation

The local evaluator was independently tested using controlled
positive and negative examples.

| Calibration Scenario | Faithfulness Score |
|---|---:|
| Known grounded answer | 1.00 |
| Deliberately contradictory answer | 0.00 |

Subsequent evaluations exposed limitations in the local evaluator,
including:

- Incorrect rejection of grounded answers.
- Incorrect interpretation of retrieved context.
- Rejection of semantically equivalent paraphrases.
- Inaccurate assessments of missing information.

Controlled experiments reproduced these scoring issues using
both full and focused retrieval contexts.

This investigation demonstrated the importance of evaluator
calibration, human review, and deterministic assertions when
implementing AI quality gates.

Evaluation failures are treated as investigation signals rather
than automatically classified as confirmed application defects.

## Risk-Based Quality Gates

The framework applies configurable metric thresholds based on
business risk.

| Risk Level | Correctness | Faithfulness | Contextual Recall |
|---|---:|---:|---:|
| High | 0.90 | 0.90 | 0.90 |
| Medium | 0.80 | 0.90 | 0.80 |
| Low | 0.70 | 0.80 | 0.70 |

Unanswerable scenarios use a reduced metric set.

### Quality Gate Outcomes

| Status | Description |
|---|---|
| PASS | All configured requirements are satisfied |
| REVIEW_REQUIRED | Failed or missing metrics require investigation |
| BLOCKED | Mandatory source documents are missing |

Both BLOCKED and REVIEW_REQUIRED prevent automatic release approval
within the test framework.

Thresholds are experimental and require further calibration before
production use.

## Regression Results

| Test Suite | Passed | Failed |
|---|---:|---:|
| Deterministic retrieval tests | 6 | 0 |
| Quality gate unit tests | 5 | 0 |
| Total | 11 | 0 |

Fast regression pass rate: **100%**

An earlier focused live DeepEval regression identified both genuine
retrieval defects and evaluator reliability issues.

The retrieval configuration was optimized and the previously
failing deterministic retrieval test subsequently passed.

Full semantic regression after optimization remains outstanding.

## Project Structure

```text
RAG-Quality-Engineering-Lab/
├── app/
│   ├── __init__.py
│   ├── ingest.py
│   ├── embeddings.py
│   ├── retriever.py
│   ├── generator.py
│   └── rag_pipeline.py
├── knowledge_base/
│   ├── vpn_policy.md
│   ├── password_policy.md
│   ├── incident_response_policy.md
│   ├── software_installation_policy.md
│   └── it_support_sla.md
├── evaluations/
│   ├── __init__.py
│   ├── judge.py
│   ├── judge_smoke_test.py
│   ├── metrics.py
│   ├── run_evaluation.py
│   ├── diagnose_judge.py
│   ├── golden_dataset.json
│   ├── experiment_top_k.py
│   └── quality_gate.py
├── tests/
│   ├── test_rag_regression.py
│   └── test_quality_gate.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10 (tested with Python 3.10.9)
- Git
- Ollama
- Internet connection for initial dependency and model downloads
- Sufficient RAM and storage for local language models

Recommended hardware:

- 16 GB RAM or greater
- At least 15 GB of available storage
- Compatible GPU recommended, but not required

CPU-only inference is possible but may be considerably slower.
Actual hardware requirements depend on model configuration.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/RAG-Quality-Engineering-Lab.git

cd RAG-Quality-Engineering-Lab
```

### 2. Install Ollama

Download Ollama:

https://ollama.com/download

Verify the installation:

```bash
ollama --version
```

Ensure the local Ollama server is running.

If the server is not running automatically, start it in a
separate terminal:

```bash
ollama serve
```

### 3. Download the Required Models

```bash
ollama pull nomic-embed-text
ollama pull qwen2.5:3b
ollama pull llama3.1:8b
```

Verify that the models are available:

```bash
ollama list
```

| Model | Responsibility |
|---|---|
| nomic-embed-text | Document and query embeddings |
| qwen2.5:3b | RAG answer generation |
| llama3.1:8b | AI evaluation |

### 4. Create a Virtual Environment

Windows PowerShell:

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### 5. Install Dependencies

```bash
python -m pip install --upgrade pip

python -m pip install -r requirements.txt
```

The application uses local models and does not require an
OpenAI API key or paid inference account.

The default Ollama endpoint is:

```text
http://localhost:11434
```

## Running the Application

Execute the complete RAG pipeline:

```bash
python -m app.rag_pipeline
```

The application will:

- Load the synthetic IT policy documents.
- Generate document embeddings.
- Build the vector index.
- Retrieve relevant information.
- Generate answers to sample questions.
- Display the retrieved source filenames.

### Example

Question:

```text
What are the password requirements for administrator accounts?
```

Expected answer:

```text
Privileged administrator accounts require passwords
containing at least 20 characters.
```

Retrieved sources may vary depending on the model and
retrieval configuration.

## Running the Evaluation Framework

### Validate the Local Evaluator

```bash
python -m evaluations.judge_smoke_test
```

### Evaluate a Live RAG Response

```bash
python -m evaluations.run_evaluation
```

### Investigate Evaluator Reliability

```bash
python -m evaluations.diagnose_judge
```

### Reproduce the Retrieval Experiment

```bash
python -m evaluations.experiment_top_k
```

### Run the Fast Regression Suite

```bash
python -m pytest tests/ -v -k "not test_live_evaluation"
```

Expected result on the validated configuration:

```text
11 passed
```

### Run the Full AI Regression Suite

```bash
python -m pytest tests/ -v -s
```

### Run a Specific AI Evaluation

```bash
python -m pytest tests/test_rag_regression.py -v -s -k "test_live_evaluation and multi_policy"
```

Live AI evaluations may take several minutes depending on
hardware capabilities.

Some semantic evaluations may require human review due to the
documented limitations of the local evaluator.

## Security and Privacy

- Only fictional policy documents and synthetic test data are used.
- No production credentials or API keys are required.
- Model inference is performed locally through Ollama.
- Environment files, local caches, databases, and private reports
  should not be committed.
- Local inference does not automatically guarantee that all
  third-party telemetry is disabled.
- Do not use confidential company documents without appropriate
  authorization and additional privacy controls.

## Known Limitations

- Small synthetic knowledge base and golden dataset.
- Temporary in-memory vector storage.
- Whole-document embeddings rather than advanced chunking.
- Context noise at higher Top-K configurations.
- Inconsistent generated source citations.
- Local LLM evaluator reliability limitations.
- Full semantic regression after optimization is outstanding.
- Experimental quality thresholds.

## Future Enhancements

- PDF and additional document format support.
- Advanced document chunking.
- Adaptive retrieval and query decomposition.
- Retrieval reranking.
- Citation accuracy testing.
- Prompt injection and security testing.
- Larger human-reviewed evaluation datasets.
- FastAPI integration.
- Evaluation dashboards and CI/CD quality gates.

## Conclusion

Effective AI quality engineering requires more than validating
whether an LLM generates a plausible response.

This project demonstrates how retrieval testing, grounded generation,
semantic evaluation, deterministic assertions, evaluator validation,
and business risk can be combined into an end-to-end AI quality
engineering strategy.
