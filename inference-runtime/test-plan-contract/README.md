# Test-plan reliability: reduce the model's responsibility

The eight-task CUDA benchmark exposed a repeatable failure: the model confused a source evidence ID (`E2`) with a test candidate ID (`T-11`) and omitted a required source citation. Increasing parallelism did not change this error.

The development candidate narrows model output to a single enum: a candidate ID or `ABSTAIN`. Code validates the input namespaces and maps the selected candidate to its evidence. Valid references do **not** establish semantic correctness. Every model-generated advisory remains subject to independent semantic review; no tests are executed. For already structured trigger and outcome sets, deterministic matching selects a unique qualifying candidate or abstains, without a model call.

## Measured synthetic development results

| Measure | Single lane | Two lanes |
| --- | ---: | ---: |
| Correct selections | 8/8 | 8/8 |
| Newly created development examples | 7/7 | 7/7 |
| Known regression | Pass | Pass |
| Correct tasks/minute (observed, excluding preload/warm-up) | 41.33 | 73.98 |
| GPU teardown | Verified | Verified |

Observed correct-task goodput improved 1.79x **within this separate contract-specific experiment**; the tasks and schema differ from the initial eight-task benchmark, so the numbers are not directly comparable. Seven cases are new development fixtures, not an independent blind natural-language holdout. One run is not a production reliability estimate. The separate structured fixture suite scored 8/8 and rejected 8/8 invalid outputs without inference. The actual CUDA run did not include that suite.

The local harness passed 14 offline tests. This public extract includes the pure contracts, synthetic fixtures, allowlisted recorded selections and three runnable tests. The private GPU launcher and queue orchestration are excluded.

```bash
cd inference-runtime/test-plan-contract
python -B -m unittest -v
```

[Recorded development results](development-evidence.json). No production promotion, queue integration, commercial earnings or generalised natural-language accuracy are claimed.

## Independent natural-language holdout and queue pilot

A separate evaluator authored twelve new scored cases, two malformed duplicate-identity cases, and an unscored warmup, with expected selections frozen before generation. The first launch stopped before generation due to a CLI variable shadowing bug; the corrected launcher ran the identical input and answer files. 11 offline tests included a regression test through the actual CLI entry point. The single-lane holdout yielded 12/12 structurally valid outputs, but only **10/12 semantic selections** were correct. HOLD-03 and HOLD-10 each had two valid candidates; the model selected one when the contract required abstention. Two malformed inputs were blocked before generation; resource teardown passed. The serial quality gate withheld paired testing. These are measured results, not a pass. [Inputs](nl-holdout-input.json), [frozen expected](nl-holdout-expected.json), [recorded results](nl-holdout-evidence.json).

In parallel, a separate local SQLite integration pilot passed 21/21 offline tests for durable deduplication, concurrent leases, cancellation and recovery, stale result fencing, and resource/semantic gates. The synthetic CLI run accepted two deterministic results and quarantined one structurally valid but semantically unverified advisory. One mock worker call, zero actual model calls or external actions. Logical lease capacity is not a guarantee of OS process termination after expiry; no production rollout. The implementation is not published in this extract.

Next investigate candidate-by-candidate semantic assessment with deterministic uniqueness and abstention; evaluate against new independent data.

## Candidate-level revision

[Candidate-by-candidate contract v2](candidate-v2/) corrected both previously exposed ambiguity failures; 39/40 candidate labels and 13/14 fully correct development tasks in both lanes. One uncertainty classification still failed. The independent new holdout is still sealed; no promotion.
