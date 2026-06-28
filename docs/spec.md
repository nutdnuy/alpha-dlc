# Alpha-DLC Method Definition

Alpha-DLC, or Alpha Development Life Cycle, is a staged workflow for AI-assisted quantitative alpha research.

The methodology is designed to make alpha research:

- auditable,
- reproducible,
- budget-aware,
- resistant to pass chasing,
- useful across AI agents and research platforms.

## Non-Goals

Alpha-DLC does not:

- predict returns,
- guarantee platform acceptance,
- replace empirical validation,
- bypass platform rules or data licenses,
- encourage live trading without independent risk review.

## Tenets

1. **Methodology first.** The core workflow should be useful even without special software.
2. **Reproducible lineage.** Every candidate keeps source, hypothesis, fields, expression/code, settings, result, repair path, and decision.
3. **Human in the loop.** AI proposes; a human approves research direction, budget, and final promotion.
4. **No pass chasing.** Do not keep mutating weak or redundant ideas merely to cross a threshold.
5. **Negative results are assets.** Failed ideas, syntax problems, weak fields, and overfit patterns should be logged.
6. **Portfolio marginal value matters.** A candidate is valuable when it adds useful independent information, not only when it has attractive standalone metrics.
7. **Budget is strategy.** Research time, compute, API limits, and attention are scarce.
8. **Tool agnostic.** The workflow should work with notebooks, local backtesters, hosted alpha platforms, and AI agents.

## Phase A0: Scope

Purpose: define what research question is being pursued and what constraints apply.

Required artifacts:

- `00-charter.md`

Minimum content:

- objective,
- platform or backtest environment,
- universe,
- baseline settings,
- budget,
- stop rules,
- promotion rules.

Gate: do not generate candidates until objective and budget are explicit.

## Phase A1: Source and Hypothesis

Purpose: turn a source into a testable economic mechanism.

Sources can include:

- papers,
- practitioner posts,
- datasets,
- existing factors,
- platform documentation,
- failed or passed alpha examples,
- market microstructure observations.

Required artifacts:

- `01-source-log.md`
- `02-research-card.md`

Gate: reject or park sources that cannot be mapped to available data without hand-waving.

## Phase A2: Candidate Construction

Purpose: create testable candidate expressions or factor code.

Required artifacts:

- `03-candidate-pack.csv`
- `04-static-validation.md`

Static validation should check:

- field availability,
- operator/function availability,
- syntax,
- unit or scale plausibility,
- missing data assumptions,
- complexity,
- known leakage risks.

Gate: no empirical testing until static validation passes or the exception is recorded.

## Phase A3: Empirical Validation

Purpose: test candidates and classify evidence.

Required artifacts:

- `05-simulation-results.csv`
- `06-diagnostics.md`

Triage buckets:

| Bucket | Meaning |
| --- | --- |
| `pass` | Clears the current hard or benchmark gate |
| `has_signal` | Fails, but has repairable evidence |
| `no_signal` | Weak, invalid, unstable, or not worth more budget |
| `blocked` | Testing was blocked by auth, data, platform, or tooling |

Gate: no repair, mix, or promotion without recorded results and a diagnosis.

## Phase A4: Evolution

Purpose: decide whether to repair, mutate, mix, simplify, or kill the candidate.

Required artifacts:

- `07-repair-log.md`
- `08-portfolio-review.md`

Allowed evolution moves:

- repair a known failure,
- preserve the mechanism while changing field proxy, horizon, smoothing, ranking, gating, or neutralization,
- mix genuinely different signal families,
- simplify an overfit expression,
- kill the idea and log why.

Gate: every repair must state the failure it addresses and the mechanism it preserves.

## Phase A5: Operations

Purpose: turn research output into managed memory.

Required artifacts:

- `09-decision-record.md`
- `registry-update.csv`
- `failure-memory.md`

Gate: no submit-ready claim without empirical evidence, lineage, final settings, portfolio review, and a decision record.

## Status Model

Recommended statuses:

| Status | Meaning |
| --- | --- |
| `idea` | Source or hypothesis exists, no candidate yet |
| `candidate` | Candidate exists, not tested |
| `static_validated` | Candidate passed static checks |
| `blocked` | Testing blocked |
| `no_signal` | Rejected or parked |
| `has_signal` | Worth targeted repair |
| `hard_pass` | Passed current hard checks |
| `overfit_risk` | Needs simplification or rejection |
| `mix_candidate` | Useful for combination tests |
| `submit_ready` | Ready for final human review |
| `submitted` | Accepted into platform/book workflow |
| `retired` | Preserved only as memory |

## Evidence Separation

Research notes should separate:

- facts from sources,
- assumptions made during translation,
- interpretations of empirical results,
- recommendations or next actions.

This is especially important when an AI agent generated the candidate.

