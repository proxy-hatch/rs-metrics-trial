---
date: 2026-12-10
by: reviewer
source: https://github.com/proxy-hatch/rs-metrics-trial/pull/33#discussion_r4870286559
pr: 33
path: src/rs_metrics_trial/receipts.py
category: float-money
rungs: [1, 2]
prevention: A cents type or formatter so that no code divides money by 100, and a check that flags float money, so that prices stay in whole cents.
status: proposed
task: https://github.com/proxy-hatch/rs-metrics-trial/issues/36
---
A Reviewer on PR #33 asked for money in whole cents, because a float rounds wrongly. The request repeats float-money-1: the parcel rates in `rates.py` still return euros as floats. PR #33 formatted the price with divmod in `receipts.py`.
