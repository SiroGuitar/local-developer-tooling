# Local LLM inference: throughput, evaluation and safe admission

**Engineering case study | 28 December 2026 | Experimental, AI-assisted independent research**

The aim was to increase local inference throughput without treating faster model output as verified work. The project compares one and two concurrent inference requests on a single RTX 4090, exposes a reliability failure instead of bypassing it, and keeps proposed parallel job admission separate from live execution. The private orchestration and deployment code are not published here; this exhibit provides runnable offline admission logic, synthetic evaluation inputs, and an allowlisted excerpt of measured results.

## Results and scope

**Narrow benchmark (Ollama 0.40.26, Qwen3.6 27B Q4_K_M, 4,096-token context per lane, quantised KV cache):** two identical synthetic reconciliation tasks run in each configuration after a separate warm-up. The result was recorded on one Windows workstation with an RTX 4090 24 GB. These are measurements from one comparison, not estimates of sustained production performance.

| Metric | 1 lane | 2 lanes |
| --- | ---: | ---: |
| Generated tokens | 203 | 203 |
| Raw request makespan (s) | 4.490234 | 2.601496 |
| Observed wall time (s) | 5.049953 | 2.850914 |
| Aggregate output tokens/s, raw | 45.21 | 78.03 |
| Aggregate output tokens/s, observed | 40.20 | 71.21 |
| Correct objective fields | 14/16 | 14/16 |
| Fully correct tasks | 1/2 | 1/2 |
| Request overlap (s) | 0 | 2.578907 |
| Minimum free GPU memory (MiB) | 5,688 | 5,262 |
| Free GPU memory restored (MiB) | 22,636 | 22,636 |

Raw throughput improved by 1.73x; observed throughput also improved, while accuracy **did not improve**. Task B omitted a missing record and incorrectly flagged other records. Both configurations made the same two mistakes; warm-up was 6/8 in each. A schema-valid answer is not necessarily correct. The comparison therefore does not justify promoting dual-lane routing into production.

## Investigation: blocked startup to bounded CUDA recovery

1. A broader eight-fixture test was built with a predefined quality gate. Its first live attempt failed **before inference content**: a child process returned Windows error 5 during identity inspection, then was replaced. The test refused to treat the replacement as the original authorised process. It cleaned up instead of retrying blindly.
2. Launching the installed llama-server directly made process ownership easier to pin, but the first attempt fell back to CPU. The readiness gate stopped before any model response.
3. Inspecting the [version-pinned upstream implementation](https://github.com/ollama/ollama/blob/v0.40.26/llm/llama_server.go) (`SetupLlamaServerCommandEnv`, `findLlamaServerGPUBackend`) identified the missing process-local `GGML_BACKEND_PATH` and relevant library search order. A no-model device discovery probe confirmed CUDA before another model load was allowed. No driver changes or global environment edits were needed.
4. The isolated direct runtime then passed one frozen synthetic `QA-01` test: exact process-handle ownership, unauthenticated local endpoint returning HTTP 401, detected GPU backend and full offload gate, 169 input tokens, 48 generated tokens, and 4/4 answer fields correct. Clean teardown restored 22,708 MiB free GPU memory to its starting value. The local endpoint was loopback-only; the ephemeral API key was not persisted. Local same-user access is not a full security boundary.

The direct test is **single-fixture compatibility evidence**, not the two-lane benchmark. The later eight-task direct-runtime comparison below was completed, separately from this compatibility experiment. Selected binaries and model metadata were checked; a full model-blob rehash and complete dependency closure were not established. The redacted receipt is a record of our own observations, not an independent attestation.

## Architecture and admission boundary

```mermaid
flowchart TD
    A[Bounded synthetic or attested public manifest] --> V[Deterministic validation]
    V -->|invalid, duplicate, private, or mutation scope| X[BLOCKED]
    V -->|exact arithmetic| D[DETERMINISTIC: no model]
    V -->|long context or unsupported kind| S[SERIAL REVIEW]
    V -->|bounded evidence verdict| C[SHORT LANE CANDIDATE]
    C --> G[Static groups of at most 2]
    G --> T[Exact formatted token gate required]
    T --> H[Independent review required]
    H --> Z[Dispatch disabled in this exhibit]
```

The [admission module](admission.py) and [16 unit tests](test_admission.py) are extracted from the experimental offline candidate. They are runnable without a model or network. The admission module checks strict fields, provenance *attestation* (not authenticity), allowed scope, fresh state, schema, bytes, duplicates and references. It diverts exact integer arithmetic to deterministic logic rather than an LLM. Equal record counts do not prove identity or data integrity. Suspicious text checks are a convenience, **not** a complete privacy or prompt-injection defence. Instructions embedded in evidence never authorise actions. The candidate only proposes two-slot grouping; no actual lease, durable deduplication, tokenization, queue dispatch, or broker/browser action exists in this module.

## Reproduce the offline checks

Requirements: Python 3.11+ (standard library only). No GPU, credentials, installation or network is needed.

```bash
cd inference-runtime
python -B -m unittest -v
python -B admission.py demo.json
```

Expected: 17 tests pass (16 admission tests plus one recorded-response re-scoring test); two synthetic advisory candidates, one exact arithmetic task, one serial-review task, one blocked private task. `dispatch_permitted` and `queue_mutated` are false. The tests include duplicate keys, IDs and payloads, private/unapproved scope, invalid evidence IDs, input bounds and an injection-like evidence string.

The [benchmark evidence](benchmark-evidence.json) contains the synthetic prompts, expected fields, actual parsed model results, scores, durations, overlap and resource cleanup. You can inspect raw aggregate throughput and independently re-score the recorded answers using the following read-only example:

```python
import json
from pathlib import Path

run = json.loads(Path('benchmark-evidence.json').read_text())['throughput']
expected = {task['id']: task['expected'] for task in run['tasks']}
for mode in run['modes']:
    measured = mode['measured']
    responses = measured['responses']
    tokens = sum(response['eval_count'] for response in responses)
    checks = [value == response['parsed'].get(key)
              for response in responses
              for key, value in expected[response['task']].items()]
    print(mode['lanes'], round(tokens / measured['raw_makespan_seconds'], 2),
          sum(checks), len(checks))
```

Expected: `1 45.21 14 16` and `2 78.03 14 16`. This reproduces the arithmetic/scoring of **recorded** responses, not live generation or timing. The raw private launcher and logs are intentionally not included. Repeating the live experiment requires the specified runtime/model, dedicated local GPU capacity, controlled process ownership, recorded timing and independent teardown verification, with no fallback that silently weakens identity/authentication gates.

## Broad direct-runtime evaluation: completed, not promoted

[Eight frozen synthetic fixtures](fixtures.json) cover positive/negative release QA, buyer eligibility and abstention, read-only browser advisory and disallowed action, extraction and test planning. This is a distinct `decision/action/evidence/value` schema, not the router's `verdict/evidence_ids` contract. Adaptation and integration must be separately verified. The initial harness passed 95 offline tests, but its live attempt stopped at process identity verification. A separate direct-runtime evaluation was then implemented with 18 offline tests for the explicitly approved manual run (including resource guards and exact CLI opt-in). Normal interactive keyboard use no longer blocks that one-off run; CPU, RAM, GPU reserve, thermal, workload, identity, local authentication and teardown checks remain mandatory. No unattended or production setting was changed.

| Completed direct-runtime evaluation | 1 lane | 2 lanes |
| --- | ---: | ---: |
| Aggregate output tokens/s (raw) | 44.80 | 76.29 |
| Correct tasks/minute (observed, excluding preload/warm-up) | 23.10 | 42.23 |
| Correct fields | 30/32 | 30/32 |
| Fully correct tasks | 7/8 | 7/8 |
| All critical fields passed | No | No |
| Minimum free GPU memory (MiB) | 6,674 | 6,268 |
| GPU teardown verified | Yes | Yes |

The same wrong evidence selection on TEST-01 occurred in both modes: evidence E2 and value E2 rather than evidence E1 + E2 and candidate ID T-11. Both configurations failed the critical gate; speed increased but neither qualified for deployment. Observed goodput improved 1.83x; raw token throughput improved 1.70x. All four paired requests overlapped. These are single-run results on synthetic tasks, not a reliability rate or a claim about customer work. [Allowlisted direct evaluation receipt](direct-eval-evidence.json) records the parsed synthetic answers, per-field checks, timing and teardown; compare them with the frozen fixtures to re-score them offline.

The proposed acceptance gate is at least 30/32 objective checks, 7/8 fully correct tasks and every critical check passing in each mode, no loss of baseline correctness, at least four overlapping pairs, and >=1.15x correct-task goodput before considering promotion. More repeated trials and fault-injection cases would still be required. No new production deployment, paid call, actual customer transaction, or commercial earnings are claimed.

## Follow-up: reliability remediation

[Typed test-plan reliability contract](test-plan-contract/) narrows generation to a candidate ID, handles citations in deterministic code, and bypasses the model entirely when inputs are already structured. The known regression and seven fresh development cases all passed in both lanes (1.79x observed correct-task goodput); a separate independent natural-language holdout then scored 10/12 (both failures on ambiguity), and the isolated queue pilot passed 21 offline tests with a mock worker. No production rollout or real worker integration. The original broader benchmark is preserved unchanged.

## Practical hybrid workflow

[Real owner-site QA workpack](own-site-qa/) applies deterministic checks and independent visual review to the public WebKompas website: 3 pages, 6 viewport screenshots, 66 factual passes and 16 unresolved review questions retained. A sample PDF and scope limits are included. No paid customer project or live autonomous dispatch.

## What this case demonstrates

- Local LLM serving and resource/latency measurement, including the difference between aggregate tokens and fully correct outputs.
- Fault isolation using controlled experiments, version-specific upstream source, and explicit process identity rather than bypassing a gate.
- Evidence-based release judgement: deterministic checks, structured outputs, independent review, fail-closed boundaries, and reproducible offline tests.
- Limitations and honest next steps: a narrow result, a completed broader evaluation with a critical failure, and no proof of autonomous production delivery.

This is an independent, AI-assisted project (I use specialist agents to accelerate implementation and verification). The working samples and experiment records establish what was built and tested; they do not certify individual coding proficiency or customer results. I am developing the ability to reproduce, explain and extend these systems independently.

[Public development log on X](https://x.com/Scerd/status/2137568781602074833)
