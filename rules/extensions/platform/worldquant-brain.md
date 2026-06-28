# Extension: WorldQuant BRAIN Platform

This optional extension adds platform-aware checks for WorldQuant BRAIN style alpha research. Keep this file public-safe: do not store credentials, cookies, private alpha IDs, or account-specific data.

## Rule WQB-01: Platform Settings Must Be Explicit

Record region, universe, delay, neutralization, decay, truncation, pasteurization, NaN handling, and any platform-specific settings before testing.

Verification:

- Candidate pack contains settings columns.
- Missing settings are marked as assumptions or blockers.

## Rule WQB-02: Field and Operator Availability

Do not submit or simulate a candidate until required fields and operators are available in the target environment.

Verification:

- Static validation records fields and operators checked.
- Unknown fields or operators are listed as blockers.

## Rule WQB-03: Result Checks Are Evidence, Not Proof

Passing platform checks is not sufficient for a submit-ready claim.

Verification:

- Decision record includes correlation, redundancy, and portfolio marginal-value review.
- If a check is unavailable, the exception is explicit.

## Rule WQB-04: Respect Platform Limits

Agents must respect platform terms, rate limits, auth boundaries, and user-approved budgets.

Verification:

- Run log records worker count or request budget when relevant.
- Auth failures stop the run and preserve resume instructions.

