"""Project verbs and extra check steps for this repository's devctl.

rapid-ship writes this package once; the project owns it afterwards.
"""

from __future__ import annotations

import argparse
import re
from datetime import datetime

from devctl.check.steps import Step
from devctl.metrics.api import Incident, IncidentMetric, Metric, MetricContext, MetricResult


def register(commands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    """Add project verbs. Each verb sets a handler that returns the exit code:

    verb = commands.add_parser("seed-demo", help="Load demo data")
    verb.set_defaults(handler=seed_demo)
    """


def check_steps() -> list[Step]:
    """Return extra steps for ./devctl check."""
    return []


# A body line "Cause: #12" names the pull request that caused the incident, and a line
# "Cause: <40-character commit SHA>" names the commit.
_CAUSE = re.compile(r"^Cause:[ \t]*(?:#(\d+)|([0-9a-f]{40}))[ \t]*$", re.MULTILINE)
_ISSUES = "[.[] | {html_url, created_at, body, pull_request}]"
_PAGE_SIZE = 100


def _cause(body: object) -> int | str | None:
    found = _CAUSE.search(body) if isinstance(body, str) else None
    if found is None:
        return None
    return int(found[1]) if found[1] else found[2]


class IncidentIssues(IncidentMetric):
    """Issues labelled incident that were opened in the span, with the cause each one names."""

    id = "incidents"
    title = "Incidents"

    def measure(self, context: MetricContext) -> MetricResult:
        incidents: list[Incident] = []
        page = 1
        while True:
            path = (
                f"repos/{context.repository}/issues?labels=incident&state=all"
                f"&per_page={_PAGE_SIZE}&page={page}"
            )
            rows = context.get(path, _ISSUES)
            if not isinstance(rows, list):
                raise TypeError(f"GitHub returned {type(rows).__name__} for {path}, not a list")
            for row in rows:
                opened = datetime.fromisoformat(row["created_at"])
                if row["pull_request"] is None and context.since <= opened <= context.until:
                    incidents.append(Incident(row["html_url"], opened, _cause(row["body"])))
            if len(rows) < _PAGE_SIZE:
                return MetricResult(len(incidents), items=tuple(incidents))
            page += 1


def metrics() -> list[Metric]:
    """Return project-defined metrics for ./devctl metrics.

    Each metric must be deterministic and must not run a model; devctl cannot check either. A
    metric that needs a credential other than the GitHub token reads it from the environment.
    """
    return [IncidentIssues()]
