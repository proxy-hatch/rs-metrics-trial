---
date: 2026-12-10
by: reviewer
source: https://github.com/proxy-hatch/rs-metrics-trial/pull/33#discussion_r4870286548
pr: 33
path: src/rs_metrics_trial/receipts.py
category: personal-data-in-log
rungs: [2]
prevention: A check that fails a log call which names a customer, so that personal data never reaches the log.
status: proposed
task: https://github.com/proxy-hatch/rs-metrics-trial/issues/37
---
A Reviewer on PR #33 found a log call that wrote a customer's name, which exposes personal data. Commit f1beed2 removed the call. No check stops a log call from naming a customer again.
