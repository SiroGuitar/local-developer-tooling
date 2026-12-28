# Local developer tooling

This exhibit pairs a transparent retrieval baseline with a regression case from LocalCoder. It shows how to make behaviour inspectable before assessing a model or exposing an integration.

## My role

LocalCoder was part of my independent AI-assisted tooling work. The underlying private project explores indexing, search and local model integration. This portfolio work uses a fresh Python example and documents a repair performed on an isolated copy of a separate Python adapter. It includes neither private implementation.

```mermaid
flowchart LR
    Q[Short query] --> Terms[Normalise terms]
    Docs[Three fictional support notes] --> Match[Match and rank known sources]
    Terms --> Match
    Match --> Output[Source names and matched terms]
```

## Run and verify

Python 3.11 or later. The standard library is the only dependency.

```bash
python -B retrieve.py "rollback keyboard" --limit 1
python -B -m unittest discover -s tests -v
```

The query ranks `release-checks.md` first and returns the two matching terms. Five tests cover known-answer queries, abstention, a stable order for ties, allowed source names and input limits. This baseline is fixed to three bundled notes. It makes no model calls, opens no user-selected directories and changes no files.

## Regression evidence

[The private adapter case](case.md) describes the failing test and the isolated fix at the interface level. Tests used only fake clients. The adapter and any work involving real integrations remain private. An appropriate next step for retrieval is a larger held-back query set and a comparison between keyword and embedding approaches using the same synthetic documents.

## Restricted local browser worker

[Engineering case study and reproducible fixture](browser-worker/README.md): AI-assisted, read-only LLM navigation with deterministic action admission, 13 policy tests, measured local-model results and a retained preflight failure.

## Local inference engineering and evaluation

[Case study and runnable offline admission policy](inference-runtime/README.md): measured Qwen 27B throughput on an RTX 4090, documented CUDA startup failures and recovery, 16 deterministic admission tests, synthetic benchmark evidence, and an explicit release gate. Experimental, not deployed.
