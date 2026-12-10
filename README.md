# rs-metrics-trial

rs-metrics-trial is a scratch repository for a live trial of rapid-ship's `./devctl metrics`. Its pull requests change, revert, move and close a few small modules, so that the metrics have something to count. It ships nothing: do not depend on it, and do not open pull requests against it.

## Run it

The modules need no setup beyond `uv sync`. `uv run pytest` runs their tests.

## Check a change

`./devctl check` runs every check CI requires. Add `--tier fast` for the quick subset that the pre-commit hook runs. `./devctl doctor` reports the tools, settings and GitHub configuration this machine and repository lack.

## Work on it

Agent instructions start at [AGENTS.md](AGENTS.md), which lists the commands, the directory guides and the Rules. The parts of the system and how data moves between them are in [ARCHITECTURE.md](ARCHITECTURE.md).

Scratch note H2: this line is in a pull request that the trial never merges.
