# Production Readiness Checklist

## Backup and Recovery
- [ ] Backup policy defined for source and target databases
- [ ] Point-in-time restore retention validated
- [ ] Restore drill procedure documented and owner assigned

## HA and DR
- [ ] Target service HA configuration documented
- [ ] Region-level DR approach documented
- [ ] RPO and RTO approved by stakeholders

## Security and Access
- [ ] No plaintext secrets in repository
- [ ] Key Vault secret references configured
- [ ] Least-privilege service accounts and RBAC approved
- [ ] TLS and certificate handling documented

## Networking
- [ ] Ingress model selected (public/private)
- [ ] Egress allowlist approved
- [ ] Private endpoint and DNS design validated
- [ ] NSG/firewall rules reviewed

## Monitoring and Operations
- [ ] Application and DB dashboards defined
- [ ] Alert thresholds and escalation matrix documented
- [ ] Runbooks for incident, rollback, and hypercare approved
- [ ] Operational handover completed
