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
