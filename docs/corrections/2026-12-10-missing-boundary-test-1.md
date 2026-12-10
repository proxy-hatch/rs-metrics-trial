---
date: 2026-12-10
by: human
source: https://github.com/proxy-hatch/rs-metrics-trial/pull/33#issuecomment-7581782759
pr: 33
path: tests/test_receipts.py
category: missing-boundary-test
rungs: [3]
prevention: The author tests each money function at zero and at its other boundary values before asking for review.
status: open
---
The owner asked on PR #33 for a test of an item that costs 0 cents. Commit f1beed2 added `test_an_item_that_costs_nothing_shows_zero_dollars`. No check can tell whether a function has its boundary tests, so the rung is judgement.
