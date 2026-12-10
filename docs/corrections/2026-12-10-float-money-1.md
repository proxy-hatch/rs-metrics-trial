---
date: 2026-12-10
by: human
source: session
path: src/rs_metrics_trial/rates.py
category: float-money
rungs: [2]
prevention: A check that flags a float in a money value, so that prices stay in whole cents.
status: proposed
task: https://github.com/proxy-hatch/rs-metrics-trial/issues/36
---
In a Session the owner corrected a parcel rate that was kept in euros as a float. Money stays in whole cents.
