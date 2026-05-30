# Cutover Runbook

## Pre-Cutover
1. Freeze release window and notify stakeholders.
2. Complete final pre-checks and backup verification.
3. Confirm connectivity, DNS, TLS, and firewall rules.

## Cutover Execution
1. Pause source writes.
2. Run final sync.
3. Switch app config/secret references to target DB.
4. Restart app workloads.
5. Run smoke and validation scripts.

## Post-Cutover
1. Monitor errors, latency, and DB metrics.
2. Validate business-critical transactions.
3. Keep rollback window active for agreed duration.
