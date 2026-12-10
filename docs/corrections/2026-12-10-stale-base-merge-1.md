---
date: 2026-12-10
by: incident
source: https://github.com/proxy-hatch/rs-metrics-trial/issues/28
pr: 25
path: src/rs_metrics_trial/quotes.py
category: stale-base-merge
rungs: [2]
prevention: A required status check that runs on the current default branch, so that a pull request built on an older main cannot merge.
status: proposed
task: https://github.com/proxy-hatch/rs-metrics-trial/issues/38
---
Incident #28, "Checkout broke after a merge", names PR #25 as its cause. PR #25 called `compute_price`, which PR #24 had renamed to `price_for`. Its checks passed on the older base. `.agents/skills/rs-setup/ruleset.json` does not require a branch to be current with main.
