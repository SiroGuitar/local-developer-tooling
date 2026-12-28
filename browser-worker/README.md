# Restricted browser worker: local LLM engineering case study

28 December 2026 · AI-assisted implementation, with deterministic checks.

## Problem

A local language model should be able to inspect a page and choose the next relevant link without receiving arbitrary browser, shell, login or payment authority. I wanted to test evidence-driven navigation on an AI-operated workstation, not grant a model unrestricted access to an existing Chrome profile.

## Design

The private experimental worker splits **observation, decision, enforcement and verification**. A local Qwen3.6 27B model proposes a small JSON action; a deterministic Python policy admits only an observed link ID or existing text IDs. It does not execute generated Python or JavaScript. A fresh headless Chromium context renders a static document; JavaScript is disabled, service workers are blocked and the browser is offline. The fetcher accepts only a fixed fixture or a small explicit list of WebKompas-owned HTTPS pages. Remote redirects, non-HTML responses and oversized bodies fail closed. No browser request is forwarded to the network by the routing handler; the controlled fetcher performs the explicitly scoped GET separately.

```mermaid
flowchart LR
    A[Approved fixture or owned URL] --> B[Bounded GET or fixture]
    B --> C[Fresh offline Chromium]
    C --> D[Observed link and text IDs]
    D --> E[Local model proposes JSON]
    E --> F{Deterministic policy}
    F -->|Known approved ID| C
    F -->|Rejected| G[Stop and record]
    F -->|Extraction| H[Exact source text and URL]
    H --> I[Independent known-answer check]
```

The private adapter also checks GPU memory and utilization, CPU/RAM and workload state, exact local model identity, one shared mutex, and an empty model inventory before inference. It records intent before each model request and verifies the model unloads. No paid API fallback. The public exhibit deliberately includes only the portable observer, deterministic policy, example and sanitized test evidence; the machine-specific runtime and credentials are not published.

## Results

Measured on an RTX 4090 using Qwen3.6 27B Q4_K_M, 16K context. Timings are wall time for each admitted two-stage run (browser observations plus model calls), not general throughput.

| Task | Deterministic baseline | Local model | Result |
|---|---:|---:|---|
| Synthetic job board: find invoice budget and deliverable | 1.454 s | 25.269 s | Found £75 (fictional), one CSV and exception report |
| Owned WebKompas site: find portfolio and two project names | 1.756 s | 25.406 s | Blank Sky and Oak Cottage Independent School |

13 policy tests passed. Two model steps per successful run; zero paid API charges, no external write or login. The synthetic environment made no external requests. The owned website benchmark made exactly two approved HTTPS GETs. One earlier owned-site attempt correctly blocked before inference when an Ollama process had not yet become unambiguous after the prior run. After verifying teardown, I started a separate clean run; the successful result did not overwrite the failure receipt. The model was unloaded after each successful request, and the dedicated service was stopped after verification.

The first deterministic website check accepted generic heading text; I tightened the acceptance rule to require both exact project names and retained the original receipt. This is a small known-answer benchmark rather than proof of reliability on arbitrary websites. [Sanitized benchmark evidence](benchmark.json).

## Reproduce the public fixture

Python 3.11+ and Node.js with Playwright. The fixture uses a reserved invalid hostname and fulfills its HTML inside an offline browser; it does not make DNS or network requests. The repo contains the known-answer fixture result and standard-library policy tests.

```bash
python -B -m unittest test_policy -v
npm install --no-save --ignore-scripts @playwright/test@1.65.2
npx playwright install chromium
python -B fixture_demo.py
```

Alternatively point PLAYWRIGHT_PACKAGE_ROOT to an existing reviewed Node project containing the pinned Playwright dependency. No new credentials or model server are needed for the public fixture.

Expected: PASS with the two exact lines from the mock invoice job. This reproduces the deterministic path; it does not recreate the private model adapter. The code rejects model-supplied URLs, missing IDs, unsupported actions, conflicting counters and malformed JSON; test fixture includes an adversarial page instruction.

## Limitations and next experiment

No authentication, forms, purchases, downloads, JavaScript interactions, external browsing or production actions. This is not a general browser-security sandbox; it relies on trusted local application code, the Chromium process, and an explicit allowlist. I would expand scope only with held-back dynamic fixtures, measured task/attack success, approved API or site-specific access, and a separate approval boundary. A working demo is not evidence of paid commercial delivery. Use deterministic automation where sufficient: the baseline is substantially faster on these simple tasks.
