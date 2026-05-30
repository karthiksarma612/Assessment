# Architecture

## Current On-Prem
- Monolith app hosted on VM/docker
- Source database on VM
- NGINX entrypoint
- Direct outbound dependencies

## Target Azure
- ACR for image registry
- App Service / Container Apps / AKS runtime
- Azure managed database target (SQL DB/MI, MySQL Flexible, PostgreSQL Flexible)
- Key Vault for secrets
- Private endpoint + private DNS
- Controlled egress via NAT Gateway / Azure Firewall
- Log Analytics + Azure Monitor

## Required Diagram Content
- Source zone, discovery zone, migration zone, landing zone, managed database zone
- Ingress path and egress allowlist
