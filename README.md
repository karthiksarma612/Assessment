# Database Migration Architect Assessment Starter Pack

This repository is fully scaffolded from the assessment specification for on-prem to Azure managed database migration hands-on execution.

## What Is Included

- End-to-end starter structure for app, docker, discovery, migration, validation, CI/CD, infra, and documentation tracks.
- Working starter scripts for MySQL and PostgreSQL offline migrations.
- SQL inventory templates for SQL Server, MySQL, and PostgreSQL.
- Reconciliation, baseline, and smoke test scripts.
- CI/CD templates for GitHub Actions and Azure DevOps.
- IaC starter files for Bicep, Terraform, and Kubernetes NetworkPolicy.
- Core assessment documentation templates for architecture, cutover, rollback, hypercare, and presentation.

## Repository Structure

```text
apps/
	spring-petclinic/
	dotnet-eshop/
	python-postgres-app/
docker/
	Dockerfile.spring-petclinic
	Dockerfile.dotnet
	Dockerfile.python
	docker-compose.onprem.yml
	nginx.conf
discovery/
	db_dependency_crawler.py
	sqlserver_inventory.sql
	mysql_inventory.sql
	postgres_inventory.sql
	sample-network-flows.csv
	inventory-output/
migration/
	sqlserver/
	mysql/
	postgres/
validation/
	reconciliation.py
	performance_baseline.py
	smoke_test.sh
cicd/
	azure-pipelines.yml
	templates/
.github/workflows/
	github-actions-container-deploy.yml
infra/
	bicep/
	terraform/
	k8s/
docs/
	architecture.md
	migration-assessment-report.md
	cutover-runbook.md
	rollback-plan.md
	hypercare-checklist.md
	migration-wave-plan.md
	final-presentation.md
repos-used.md
```

## Quick Start

1. Fork the required source repositories and place code in app folders.
2. Record source fork URLs and SHAs in repos-used.md.
3. Build local monolith image and run on-prem simulation:

```bash
docker compose -f docker/docker-compose.onprem.yml up --build
```

4. Generate discovery artifacts:

```bash
python3 discovery/db_dependency_crawler.py
```

5. Run migration scripts (example: MySQL offline):

```bash
export SRC_MYSQL_HOST=localhost SRC_MYSQL_PORT=3306 SRC_MYSQL_USER=root SRC_MYSQL_PASSWORD=root SRC_MYSQL_DB=petclinic
export TGT_MYSQL_HOST=<target-host> TGT_MYSQL_PORT=3306 TGT_MYSQL_USER=<target-user> TGT_MYSQL_PASSWORD=<target-pass> TGT_MYSQL_DB=petclinic
./migration/mysql/offline_migrate.sh
```

6. Run smoke test and validations:

```bash
APP_BASE_URL=http://localhost:8080 ./validation/smoke_test.sh
python3 validation/reconciliation.py --source-counts <source.csv> --target-counts <target.csv>
```

## Environment Contract (Minimum)

- SPRING_PROFILES_ACTIVE
- DB_HOST
- DB_PORT
- DB_NAME
- DB_USER
- DB_PASSWORD
- EXTERNAL_API_URL
- APP_INSIGHTS_CONNECTION_STRING (optional)

## Mandatory Evidence Checklist

- At least one containerized app build.
- At least one real or dry-run migration path with scripts and logs.
- Discovery inventory outputs (JSON/CSV) and dependency map.
- Validation output for row counts and app smoke test.
- CI/CD pipeline definition and run evidence.
- Architecture and operational runbook documentation.

## Notes

- This starter pack intentionally uses placeholders where cloud credentials or environment-specific values are required.
- Do not commit real secrets.
- Prefer Key Vault and managed identity in cloud deployments.