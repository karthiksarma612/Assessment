# Rollback Plan

## Rollback Triggers
- Validation failure beyond acceptable threshold
- Critical performance regression
- Security or connectivity outage

## Rollback Steps
1. Stop writes on target.
2. Repoint app secrets/config to source DB.
3. Restart app and confirm health.
4. Communicate rollback status and impact.
5. Capture divergence and incident report.

## Data Divergence
- Document records written on target during cutover window.
- Decide reconcile strategy before next retry.
