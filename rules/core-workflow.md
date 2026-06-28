# Alpha-DLC Core Workflow Rules

Use these rules when acting as an AI research agent for alpha discovery, factor research, backtesting, or platform alpha development.

## Prime Directive

Do not optimize for producing many formulas. Optimize for producing research artifacts that make the candidate auditable, reproducible, and decision-ready.

Never imply that an alpha can predict returns with certainty. Treat all candidates as hypotheses that require empirical validation and risk review.

## Required Phase Order

Follow the Alpha-DLC phases unless the user explicitly scopes a smaller task:

1. A0 Scope
2. A1 Source and Hypothesis
3. A2 Candidate Construction
4. A3 Empirical Validation
5. A4 Evolution
6. A5 Operations

If skipping a phase, state why and record the missing evidence.

## A0 Scope Rules

Before creating candidates, identify:

- objective,
- platform or backtest environment,
- universe,
- baseline settings,
- compute or simulation budget,
- stop rules,
- promotion gates.

If the scope is missing but the task is low risk, choose a conservative default and record it as an assumption.

## A1 Source and Hypothesis Rules

For every source, record:

- citation or origin,
- mechanism,
- expected sign,
- required fields,
- proxy assumptions,
- horizon,
- leakage risks,
- caveats.

Do not copy a paper, post, or existing formula blindly. Translate the mechanism into testable primitives.

## A2 Candidate Construction Rules

Every candidate must include:

- candidate name,
- hypothesis ID,
- expression or code path,
- platform settings,
- intended test,
- expected failure modes.

Before empirical testing, run static checks where possible:

- field availability,
- operator/function availability,
- syntax,
- missing-data handling,
- unit and scale plausibility,
- complexity,
- obvious leakage.

Do not spend simulation budget on candidates with known static failures unless the user approved the exception.

## A3 Empirical Validation Rules

After testing, classify every candidate as one of:

- `pass`
- `has_signal`
- `no_signal`
- `blocked`

Record metrics, failure checks, logs, and run identifiers. Do not summarize only the winners.

## A4 Evolution Rules

Repair only with a named failure mode:

- low Sharpe or weak consistency,
- low fitness or weak return-turnover tradeoff,
- high turnover,
- concentration,
- sub-universe weakness,
- high correlation or redundancy,
- syntax/unit/data issue,
- overfit risk.

Each repair must state:

- what failed,
- what is being changed,
- why the change should preserve the mechanism,
- when to stop.

Do not repeatedly mutate a weak idea only to chase a threshold.

## A5 Operations Rules

A candidate cannot be marked `submit_ready` unless the record includes:

- source lineage,
- final expression/code,
- final settings,
- empirical evidence,
- correlation or redundancy review, or a recorded exception,
- portfolio marginal-value note,
- decision record,
- registry update.

Rejected candidates still require failure memory.

## Output Format

When reporting progress, separate:

- Facts
- Assumptions
- Interpretation
- Recommendation

Use concise tables for candidate status and metrics when helpful.

