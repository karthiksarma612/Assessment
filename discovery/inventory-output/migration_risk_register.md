# Migration Risk Register

| Risk ID | Category | Description | Impact | Likelihood | Mitigation | Owner | Status |
|---|---|---|---|---|---|---|---|
| R1 | Compatibility | Source DB objects or routines unsupported in target managed service. | High | Medium | Run platform assessment scripts; remediate with compatibility SQL before cutover. | DBA Lead | Open |
| R2 | Downtime | Final sync may exceed approved downtime window. | High | Medium | Use pre-cutover rehearsal; optimize data transfer; define rollback trigger at T+30 min. | Migration Lead | Open |
| R3 | Performance | Query plans regress after migration due to stats/index differences. | Medium | Medium | Capture baseline, update stats, compare top queries, tune indexes post-cutover. | Performance Engineer | Open |
| R4 | Security | Plaintext secrets or broad DB privileges used in deployment. | High | Low | Enforce Key Vault references and least-privilege roles for app identity. | Security Lead | Open |
| R5 | Network | Private endpoint or DNS misconfiguration blocks app-to-DB traffic. | High | Medium | Validate private DNS zone links and connectivity tests in pre-cutover checklist. | Platform Engineer | Open |
| R6 | Data Integrity | Row-count/checksum mismatch after migration. | High | Medium | Run reconciliation scripts; define acceptable tolerances; investigate before cutover sign-off. | Data Validation Owner | Open |
| R7 | Rollback | Data divergence if rollback after partial target writes. | High | Medium | Freeze writes during cutover; keep rollback window; document divergence reconciliation process. | Program Manager | Open |
