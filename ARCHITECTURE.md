# rs-metrics-trial architecture

## Purpose and context

rs-metrics-trial is a scratch repository for a live trial of rapid-ship's `./devctl metrics`. It ships nothing, and nothing depends on it. Its product code is a set of small Python modules in `src/rs_metrics_trial/`. Apart from two exceptions, the modules do no I/O: `settings.py` reads the environment, and `profiling.py` reads its arguments.

## Main parts

| Part | Where | What it does |
| --- | --- | --- |
| Settings | `settings.py`, `inputs.py` | Reads `LOG_LEVEL` and `WORKERS`, checks each value, and returns a frozen `Settings`. `inputs.py` defines the log `Level` and parses it. |
| Errors | `errors.py` | `UsageError(problem, next_step)`, the error for a problem the user can fix. |
| Prices | `catalog.py`, `pricing.py`, `coupons.py`, `checkout.py` | Unit prices in cents, the price of a quantity, coupon values, and the total of an order's lines. |
| Adjustments | `discounts.py`, `taxes.py`, `shipping.py`, `limits.py` | The discount and tax percentages, the flat shipping cost, and the clamp of a quantity to 1 to 99. |
| Rates and measures | `rates.py`, `units.py`, `weights.py`, `quantities.py` | Parcel rates in euros, grams and kilograms, and a whole number read from text. |
| Text | `quotes.py`, `summary.py`, `receipts.py`, `labels.py`, `reports.py`, `tags.py`, `states.py` | Quotes, order descriptions, receipt lines, shelf labels, report sentences, normalized tags and order states. |
| Profiling | `profiling.py` | A workload for py-spy. Its `main` is the only entry point in the product. |
| Totals helper | `totals.py` | `total_cents`, which no module imports. |

## How data moves

Callers pass values in as arguments and get values back. No module changes state between calls.

Prices and totals move in whole cents. `catalog.price_of` gives a unit price, `pricing.price_for` multiplies it by a quantity, and `checkout.checkout_total` sums the lines. `discounts.discounted`, `taxes.with_tax` and `shipping.shipping_cents` take cents and return cents. The exception is `rates.py`, which returns parcel rates in euros as floats.

Settings enter once, through `settings.load_settings`. It reads `os.environ` only when the caller passes no mapping, and returns a `Settings` for the caller to pass on. `settings.py` adds a variable's name to a problem that `inputs.py` raised.

A problem the user can fix leaves a module as a `UsageError`, with the problem and the next step. Four modules are imported by other product modules: `errors`, `inputs`, `pricing` and `settings`. Most other modules have no caller in the product and are reached only by their tests. `totals.py` is reached by neither. No entry point writes a `UsageError` to stderr yet: `profiling.main`, the only entry point, does not catch one.

## Decisions

No decision is recorded in `docs/adr/` yet. Record each decision that shapes these parts there as an ADR, and link it here.

## Work on the code

Start at [AGENTS.md](AGENTS.md). It lists the commands, the directory guides and the Rules. `./devctl check` runs every check CI requires.
