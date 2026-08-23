"""Per-call Anthropic usage capture and actual-cost computation.

ELVTR Assignment #10 requires "Total Actual Run Cost ... calculated from the
actual content generation run, not a hypothesis." This module is what makes
that possible: every live Generator/Refiner call records its own
``usage.input_tokens`` / ``usage.output_tokens`` straight off the Anthropic
response (see ``_AnthropicRole._complete`` in `generator.py`, which sets
``self.last_usage``), together with the pipeline context that made the call —
which role, which archetype request, which attempt. `orchestrate.py` moves
each captured call onto a `UsageLedger` as the GER loop runs, writes the
ledger to ``usage.json`` next to ``run_summary.json``, and folds its totals
into ``run_summary.json`` itself.

``UsageLedger`` does not know or care how it was populated. The offline and
selftest fixtures never set ``last_usage`` at all — they make no API calls —
so a ledger built from either mode is always empty, with every total at zero,
exactly like the mode that produced it.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

# USD per 1,000,000 tokens, standard (non-batch, non-cached) tier.
# Source: https://docs.claude.com/en/docs/about-claude/pricing (checked 2026-08-23).
PRICING: dict[str, dict[str, float]] = {
    "claude-sonnet-4-5": {"input_per_mtok": 3.00, "output_per_mtok": 15.00},
    # The API resolves the alias above to a dated snapshot id and reports THAT
    # in message.usage (observed live 2026-08-23); same model, same price.
    "claude-sonnet-4-5-20250929": {"input_per_mtok": 3.00, "output_per_mtok": 15.00},
}


@dataclass(frozen=True)
class UsageRecord:
    """One Anthropic API call's token usage, plus the pipeline context that made it."""

    role: str  # "generator" or "refiner"
    request_key: str
    attempt: int
    model: str
    input_tokens: int
    output_tokens: int
    stop_reason: str | None

    def as_dict(self) -> dict[str, Any]:
        return {
            "role": self.role,
            "request_key": self.request_key,
            "attempt": self.attempt,
            "model": self.model,
            "input_tokens": self.input_tokens,
            "output_tokens": self.output_tokens,
            "stop_reason": self.stop_reason,
        }


def estimate_call_cost_usd(
    model: str, input_tokens: int, output_tokens: int
) -> tuple[float | None, str | None]:
    """Dollar cost of one call, or ``(None, warning)`` when the model is unpriced.

    Never raises. An unpriced model is a reporting gap, not a reason to fail a
    run that otherwise completed and produced real content.
    """
    pricing = PRICING.get(model)
    if pricing is None:
        return None, (
            f"No PRICING entry for model {model!r}; estimated_cost_usd is "
            "null. Add it to PRICING in pipeline/usage.py to price this model."
        )
    cost = (
        input_tokens / 1_000_000 * pricing["input_per_mtok"]
        + output_tokens / 1_000_000 * pricing["output_per_mtok"]
    )
    return cost, None


@dataclass
class UsageLedger:
    """Accumulates every API call's usage for one run.

    Mutable and appended to as the GER loop runs, the same shape as
    `orchestrate.ItemOutcome` — built once per run, handed down through
    `run_item`, and read back by the output writers once the loop finishes.
    """

    mode: str = "unknown"
    records: list[UsageRecord] = field(default_factory=list)

    def record(
        self,
        *,
        role: str,
        request_key: str,
        attempt: int,
        model: str,
        input_tokens: int,
        output_tokens: int,
        stop_reason: str | None,
    ) -> None:
        self.records.append(
            UsageRecord(
                role=role,
                request_key=request_key,
                attempt=attempt,
                model=model,
                input_tokens=input_tokens,
                output_tokens=output_tokens,
                stop_reason=stop_reason,
            )
        )

    @property
    def total_input_tokens(self) -> int:
        return sum(r.input_tokens for r in self.records)

    @property
    def total_output_tokens(self) -> int:
        return sum(r.output_tokens for r in self.records)

    @property
    def api_call_count(self) -> int:
        return len(self.records)

    def estimated_cost_usd_and_warnings(self) -> tuple[float | None, list[str]]:
        """Total dollar cost across every recorded call, and any pricing warnings.

        Zero calls costs exactly zero dollars, not "unknown" — that only
        applies once a call was made against a model with no `PRICING` entry,
        in which case the total is unreliable as a whole and reported as
        ``None`` rather than guessed at from the calls that were priced.
        """
        if not self.records:
            return 0.0, []
        total = 0.0
        warnings: list[str] = []
        priced_every_call = True
        for record in self.records:
            cost, warning = estimate_call_cost_usd(
                record.model, record.input_tokens, record.output_tokens
            )
            if cost is None:
                priced_every_call = False
                if warning and warning not in warnings:
                    warnings.append(warning)
                continue
            total += cost
        return (total if priced_every_call else None), warnings
