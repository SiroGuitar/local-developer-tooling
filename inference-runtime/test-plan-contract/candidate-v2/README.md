# Candidate-by-candidate semantic evaluation

The independent v1 holdout showed two incorrect selections when multiple candidates qualified. V2 asks the model about each candidate in isolation, with a strict MATCH / NO_MATCH / UNKNOWN enum. Deterministic code then checks for complete candidate coverage and selects a unique qualifying candidate only when no unknown remains. Multiple matches and uncertainty abstain. A correctly formed verdict is not proof it is semantically valid.

The development set contains the previously exposed holdout plus the known original regression and an added unknown case. New independent data is reserved; no held-out inference occurred in this iteration.

| Measure | 1 lane | 2 lanes |
| --- | ---: | ---: |
| Correct candidate verdicts | 39/40 | 39/40 |
| All-correct complete tasks | 13/14 | 13/14 |
| Observed correct tasks/min | 11.58 | 21.44 |
| Teardown verified | Yes | Yes |

The two earlier ambiguity errors were corrected; one genuinely uncertain candidate was incorrectly classified NO_MATCH in both modes. **The quality gate failed and the independent holdout remains unused.** 1.85x observed goodput within this experiment, not a cross-set comparison. Splitting decisions into separate calls increases work per task. The next architecture should keep deterministic structured tasks local and escalate uncertain or higher-consequence semantic judgments to reviewed stronger-model or human paths; no production queue execution verified.

Pure contract and allowlisted recorded synthetic verdicts only, no runtime credentials, private queue or deployment. Run `python -B -m unittest -v` in this directory to re-score the stored outputs.
