*This project has been created as part of the 42 curriculum by slidriss.*

# RAG against the machine

## Description

This project implements a Retrieval-Augmented Generation (RAG) system that
answers natural-language questions about the vLLM codebase.

The goal is to build a complete RAG pipeline:

- ingest a source code repository,
- split files into meaningful chunks,
- index the chunks using a lexical retrieval method,
- retrieve the most relevant sources for a question,
- generate grounded answers using a local language model,
- evaluate retrieval quality using recall@k.

The project uses the provided vLLM repository as the knowledge base and
generates answers using `Qwen/Qwen3-0.6B`.

The retrieval engine is based on BM25 with a lightweight filename-aware
reranking step to improve matching between user questions and source files.

---

# Instructions

## Requirements

- Python 3.10+
- `uv` package manager

## Installation

```bash
make install
```

The project uses `uv` for dependency management.
The CPU-only PyTorch wheel source is configured in `pyproject.toml` to avoid
installing unnecessary CUDA packages on CPU-only environments.

---

# Usage

## 1. Build the index

The indexer reads the corpus from `data/raw/` and stores the generated index
under `data/processed/`.

```bash
uv run python -m src index --max_chunk_size 2000
```

The chunk size is configurable. The maximum value must remain below 2000
characters because retrieved sources are validated by the evaluator.

---

## 2. Search a single question

```bash
uv run python -m src search \
    "How to configure OpenAI server?" \
    --k 10
```

The command returns the top-k relevant source locations.

---

## 3. Search a complete dataset

```bash
uv run python -m src search_dataset \
    --dataset_path data/datasets/UnansweredQuestions/dataset_docs_public.json \
    --k 10 \
    --save_directory data/output/search_results/UnansweredQuestions
```

The output follows the required `StudentSearchResults` pydantic model.

---

## 4. Evaluate retrieval locally

```bash
uv run python -m src evaluate \
    --student_search_results_path data/output/search_results/UnansweredQuestions/dataset_docs_public.json \
    --dataset_path data/datasets/AnsweredQuestions/dataset_docs_public.json \
    --k 10
```

This command is only for local iteration.
The official grading evaluation is performed using the provided moulinette.

---

## 5. Generate an answer

```bash
uv run python -m src answer \
    "How to configure OpenAI server?" \
    --k 10
```

The retrieved sources are passed to `Qwen/Qwen3-0.6B` to generate a grounded
answer.

---

## 6. Generate answers for a dataset

```bash
uv run python -m src answer_dataset \
    --student_search_results_path data/output/search_results/UnansweredQuestions/dataset_docs_public.json \
    --save_directory data/output/search_results_and_answer/UnansweredQuestions
```

The generated file follows the required
`StudentSearchResultsAndAnswer` model.

---

# System architecture

The project is organized into several independent components:

```
src/
├── chunking/
├── indexing/
├── retrieval/
├── generation/
├── evaluation/
├── models.py
├── cli.py
└── utils.py
```

## Chunking

The `chunking` module converts source files into searchable chunks.

Two different strategies are implemented:

- Python source files
- Markdown/text files

Each chunk stores:

- source file path,
- text content,
- first character index,
- last character index.

---

## Indexing

The indexer:

1. walks through `data/raw/`,
2. selects the appropriate chunking strategy,
3. tokenizes each chunk,
4. builds a BM25 index,
5. stores the index under:

```
data/processed/index.pkl
```

The persisted index contains metadata and BM25 structures required for fast
retrieval.

---

## Retrieval

The retriever loads the persisted BM25 index and performs lexical search.

For each query:

1. the query is tokenized,
2. BM25 scores are computed,
3. filename overlap bonuses are applied,
4. results are ranked,
5. the top-k source locations are returned.

The returned objects always respect the required `MinimalSource` format:

```python
file_path: str
first_character_index: int
last_character_index: int
```

---

## Generation

The generation module:

1. receives retrieved sources,
2. reloads the corresponding text from the repository,
3. builds a context-aware prompt,
4. sends it to `Qwen/Qwen3-0.6B`,
5. returns a grounded natural-language answer.

The model is used locally through Hugging Face transformers.

---

## Evaluation

The evaluation module computes recall@k locally.

A source is considered retrieved when:

- the file path matches,
- the character ranges overlap enough.

The official evaluation is performed externally with the provided moulinette.

---

# Chunking strategy

## Python files

Python files are parsed using the built-in `ast` module.

The chunker tries to preserve code structure by grouping:

- imports,
- functions,
- classes,
- assignments,
- top-level statements.

Chunks are created while respecting the configured maximum size.

Large statements that exceed the limit are split using a sliding window
fallback.

If a Python file cannot be parsed, the system falls back to raw text
splitting.

---

## Markdown files

Markdown files are split using heading boundaries:

- `#`
- `##`
- `###`
- etc.

This keeps documentation sections together.

Oversized sections are further divided using the same sliding window fallback.

---

# Retrieval method

The retrieval system uses:

## BM25

The main ranking algorithm is:

```
rank_bm25.BM25Okapi
```

BM25 was chosen because it is:

- lightweight,
- fast,
- CPU friendly,
- well suited for source code search.

Documents and queries share the same tokenizer to ensure consistent matching.

---

## Filename-aware reranking

After BM25 scoring, a small additive bonus is applied when query tokens
also appear in the source filename.

Example:

A query containing:

```
openai server
```

will slightly favor:

```
openai_compatible_server.md
```

This improves retrieval for documentation files where important keywords are
often present in filenames rather than inside the text body.

The BM25 ranking remains the primary retrieval method.

---

# Performance analysis

The following measurements were obtained locally on the provided public
datasets with `--max_chunk_size 2000` and `k=5`:

| Measurement | Result | Mandatory threshold |
| --- | ---: | ---: |
| Full-corpus indexing | 5.5 seconds | 5 minutes maximum |
| Documentation Recall@5 | 82.0% | 80.0% minimum |
| Code Recall@5 | 64.6% | 50.0% minimum |
| Search throughput (199 questions) | about 12.4 seconds | 90 seconds for 200 questions |

The results above come from the project's local `evaluate` command. The
official score remains the one calculated by the provided moulinette during
the evaluation.

The system also enforces the evaluator's 2000-character source limit, exposes
the required Python Fire CLI, displays tqdm progress bars for batch work, and
validates exchange formats through pydantic models.

---

# Design decisions

## Metadata-only index

The index stores:

- file paths,
- character ranges,
- BM25 information.

Chunk contents are loaded again from the original repository when needed.

This avoids duplicating the complete corpus.

---

## BM25 instead of embeddings

A lexical approach was selected because:

- source code contains many exact identifiers,
- filenames and symbols are highly meaningful,
- retrieval remains fast on CPU-only machines.

---

## Structured chunking

Different file types require different strategies:

- Python benefits from AST-aware splitting.
- Markdown benefits from heading-based splitting.

This improves the quality of retrieved context.

---

## Pydantic data models

All exchanged data structures use pydantic models to guarantee:

- validation,
- type safety,
- compatibility with the evaluator.

---

# Challenges faced

## Preserving correct character offsets

The evaluator compares file paths and character ranges.

Python AST nodes provide line numbers instead of absolute offsets.

A line-offset table was implemented to convert AST positions into exact
character indexes.

---

## Keeping chunks below the evaluator limit

The evaluator rejects sources larger than 2000 characters.

The chunking system therefore combines:

- semantic splitting,
- size validation,
- sliding window fallback.

---

## Static typing and linting

The project was designed to pass:

```bash
make lint
```

with:

- flake8,
- mypy,
- strict type hints,
- documented functions.

---

# Example usage

Build the index:

```bash
uv run python -m src index --max_chunk_size 2000
```

Search:

```bash
uv run python -m src search \
    "How does vLLM manage attention memory?" \
    --k 5
```

Generate an answer:

```bash
uv run python -m src answer \
    "How does vLLM manage attention memory?" \
    --k 5
```

---

# Makefile commands

Available commands:

```bash
make install
make run
make debug
make clean
make lint
```

`make lint` runs `flake8 .` and the mandatory mypy flags specified by the
subject. `make lint-strict` is also available for stricter local checking.

---

# Resources

- BM25:
  https://www.staff.city.ac.uk/~sbrp622/papers/foundations_bm25_review.pdf

- rank_bm25:
  https://github.com/dorianbrown/rank_bm25

- Qwen3 model:
  https://huggingface.co/Qwen/Qwen3-0.6B

- Retrieval-Augmented Generation paper:
  https://arxiv.org/abs/2005.11401

- Python AST documentation:
  https://docs.python.org/3/library/ast.html


## AI usage

AI tools were used to assist with:

- discussing architecture choices,
- reviewing implementation ideas,
- improving documentation,
- debugging typing and linting issues,
- suggesting refactoring approaches.

All generated suggestions were reviewed, adapted, and tested before being
integrated into the project.
