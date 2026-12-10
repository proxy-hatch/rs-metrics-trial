---
date: 2026-12-10
by: incident
source: https://github.com/proxy-hatch/rs-metrics-trial/issues/29
pr: 5
path: src/rs_metrics_trial/taxes.py
category: rate-change
rungs: [4]
prevention: Put the rate modules in the Protected set, so that an agent's change to a rate waits for the owner.
status: proposed
task: https://github.com/proxy-hatch/rs-metrics-trial/issues/39
---
Incident #29, "The tax at checkout was wrong", names PR #5 as its cause. PR #5 raised `TAX_PERCENT` from 8 to 9, and PR #17 put it back to 8. The rate modules are not in the Protected set, so the devctl hook does not ask the owner before an agent edits a rate.
