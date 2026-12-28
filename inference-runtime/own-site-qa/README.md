# From model benchmarking to a real website QA workpack

**Owner-authorised internal WebKompas site trial | 28 December 2026 | AI-assisted engineering**

The earlier model experiments showed why speed alone is not enough to trust an agent's semantic judgments. This pilot took a different approach: run bounded deterministic checks on the owner's real public website, queue items that require judgment, and have a separate reviewer inspect the same captured evidence without repeating the network work.

| Measured scope | Result |
| --- | ---: |
| Canonical pages | 3 |
| Desktop/mobile initial viewport screenshots | 6 |
| Bounded GET/HEAD requests | 92 |
| Factual passes | 66 |
| Confirmed factual failures | 0 |
| Review / not tested | 10 / 12 |
| Independent initial-view visual reviews | 6 passed |
| Open queued review questions | 16 |
| Model generation / paid API calls | 0 |

The raw capture was recorded between 16:27:28 and 16:27:33 UTC. This is capture time, not the total delivery duration. The 16 pending questions include repeated viewport observations; they are not 16 confirmed bugs. Accessibility scanning was unavailable and contact form behavior was not tested. No changes were made to the public site.

[Download the four-page QA report with actual screenshots](WebKompas_QA_Workpack_2026-12-28.pdf). The workpack is a sample internal delivery artifact, not a paid customer project or a claim of full accessibility/website compliance. It shows how the workflow distinguishes factual checks, independent visual observations and unresolved review tasks instead of relying on model confidence. The private queue, process configuration and raw logs are not included. The isolated adapter passed nine offline tests, and its SQLite result and screenshot identities were verified. No live dispatcher integration or commercial earnings are claimed.

## Bounded follow-up — 16:37 UTC

A separate live semantic retest used 31 same-origin GETs and six views of home, work and contact, without scanner injection or CSP changes. Eight of sixteen original review questions resolved, four partially resolved and four not directly retested. All nine distinct empty-alt images were in named or redundant control/link contexts; no missing accessible-name defect was established. No console warnings/errors or resource faults were seen in the sampled retest. Contact is intentionally an email-only page; no HTML form, no email sent. Sampled solid CTA text/background contrast measured 12.76:1, not a comprehensive contrast pass. Separate local static keyboard testing passed native menu open/close and focus behavior, but exact deployed equivalence was not established, so live keyboard behavior remains untested. Axe and full accessibility conformance remain unverified. The original PDF is unchanged as a time-stamped snapshot. No production changes.

## Evidence-bound acceptance gate - 20:48 UTC

The next step was a separate, fail-closed Python validator for the exact historical workpack and follow-up, not another website scan. Eight reviewed source files are SHA-256 pinned; twelve screenshots are checked against the verified source evidence. The gate retains each original finding and records a separate bounded follow-up disposition. It refuses to equate an absent scan with a pass, or a different page/viewport with a retest.

| Validation | Result |
| --- | ---: |
| Verified source and screenshot artifacts | 20 |
| Original findings | 88 |
| Original review questions resolved / partial / not retested | 8 / 4 / 4 |
| Original criteria still REVIEW or NOT_TESTED | 14 |
| Regression tests | 15 passed |
| Final historical acceptance status | BLOCKED (expected exit 2) |

An independent reviewer reproduced the initial test suite and CLI result, identified numeric-overflow handling in JSON parsing, and the implementation was revised. The final 15-test run passed. Regressions cover tampering, missing or duplicate criteria, incorrect source chains, invented services retests, AXE misclassification, invalid timestamps, traversal/ambiguous paths, duplicate JSON keys, and non-finite numbers (including exponent overflow).

The receipt SHA-256 is `14cf4a97768bc36942d3e5bbb748e3c0f58583d08ee875720769a41191ce8226`. The original raw evidence and private implementation remain local; this public record documents the measured result rather than claiming a portable test suite. The 14 unresolved original criteria include six absent JSON-LD checks (not defects), six untested AXE checks and two unretested services console questions. The six visual passes are still initial-viewport-only. Hash binding is not authentication, fresh coverage or permission to deliver. No model calls, new HTTP requests, client communication, deployment or spending were performed. A future general acceptance gate needs independently agreed client criteria, scope/revision and freshness, new trusted evidence, and human approval. This historical sample always blocks delivery.
