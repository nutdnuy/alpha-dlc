# Extension: Budget and Operational Safety

## Rule OPS-01: Budget Is Explicit

Every run should define a maximum number of candidates, tests, or compute units.

Verification:

- Charter states the budget.
- Diagnostics report actual usage when available.

## Rule OPS-02: Stop on Auth or Access Failure

Agents should not repeatedly retry auth or access failures without user approval.

Verification:

- Blocked runs record the failure and resume instructions.

## Rule OPS-03: Preserve Run State

Long or interrupted runs must leave enough state for another agent to continue.

Verification:

- Diagnostics include completed rows, pending rows, failed rows, and next action.

