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
