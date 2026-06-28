# Extension: Leakage and Robustness

## Rule VAL-01: No Lookahead

Candidates must not use information unavailable at the decision time.

Verification:

- Research card identifies data timing assumptions.
- Candidate diagnostics note any event timing risk.

## Rule VAL-02: Horizon Consistency

The signal horizon should match the data refresh cadence and intended holding period.

Verification:

- Research card states horizon.
- Candidate settings are consistent with that horizon or explain the exception.

## Rule VAL-03: Robustness Before Promotion

A candidate should not be promoted from one attractive in-sample result alone.

Verification:

- Decision record includes at least one robustness note: split, regime, bucket, universe, correlation, turnover, drawdown, or capacity.

