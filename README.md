# Alpha-DLC

**Alpha Development Life Cycle** is a methodology for AI-assisted alpha research. It turns papers, market observations, existing factors, and generated ideas into evidence-tracked alpha candidates through staged artifacts, validation gates, repair loops, portfolio review, and durable memory.

Alpha-DLC is inspired by AI-DLC style workflow discipline, but adapted for quantitative research. It is not a trading system, not a signal vendor, and not a promise that any alpha will pass a platform gate or produce returns.

## Why This Exists

AI can generate many factor ideas quickly. That creates a new problem: without a life cycle, research becomes pass chasing, duplicated experiments, undocumented failures, and attractive backtests with weak lineage.

Alpha-DLC makes each candidate answer:

- What source or mechanism created this idea?
- What fields and assumptions translate the mechanism?
- What formula or code was tested?
- What empirical evidence was observed?
- Why was it promoted, repaired, mixed, rejected, or submitted?
- What should future agents remember?

## Lifecycle

| Phase | Question | Output |
| --- | --- | --- |
| A0 Scope | What are we researching and under what constraints? | Charter, platform, universe, settings, budget, stop rules |
| A1 Source and Hypothesis | Why should the signal exist? | Source log, research card, field map, caveats |
| A2 Candidate Construction | How will we test it? | Candidate pack, formula/code, static validation |
| A3 Empirical Validation | What happened when tested? | Backtest/simulation results, triage, diagnostics |
| A4 Evolution | Should we repair, mutate, mix, or kill it? | Repair log, mutation rationale, mix review |
| A5 Operations | Should it enter the alpha book? | Decision record, registry update, failure memory |

## Quick Start

1. Copy `rules/core-workflow.md` into your AI coding/research agent context.
2. Create a run folder with the files under `templates/`.
3. Fill `00-charter.md`, `01-source-log.md`, and `02-research-card.md` before generating candidates.
4. Add candidates to `03-candidate-pack.csv`.
5. Run static checks and record them in `04-static-validation.md`.
6. After testing, record results in `05-simulation-results.csv` and decisions in `09-decision-record.md`.

Validate a run folder:

```bash
python3 scripts/validate_run.py examples/minimal-run/alpha-dlc-docs
```

## Repository Layout

```text
docs/
  spec.md                         # Method definition
rules/
  core-workflow.md                # Agent-facing workflow rules
  extensions/                     # Optional blocking rule layers
templates/
  *.md, *.csv                     # Standard run artifacts
examples/
  minimal-run/                    # Tiny valid example
scripts/
  validate_run.py                 # Standard-library artifact checker
```

## Operating Modes

| Mode | Use When |
| --- | --- |
| `scout` | Explore a new paper, repository, dataset, or alpha example |
| `repair` | A candidate has signal but fails known checks |
| `mix` | Multiple families may add portfolio value together |
| `audit` | Review existing candidates before promotion |
| `submit` | Prepare a final decision record for a platform or alpha book |

## Design Principles

- Methodology first, tooling second.
- Keep reproducible lineage for every candidate.
- Require human approval for research direction, budget, and submission decisions.
- Treat failed experiments as reusable research memory.
- Prefer marginal portfolio value over standalone vanity metrics.
- Do not promote a candidate from a single attractive backtest.

## Status

This is an early public methodology draft. The next useful steps are:

- add more platform extensions,
- add stricter validator checks,
- add examples for local backtest workflows,
- package the rules for common AI coding agents.

## License

MIT.

