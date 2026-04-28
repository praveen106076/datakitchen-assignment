# DK-812 — Deletion-Preserving Load Mode

## Design

I implemented a new load mode called `soft_delete`. Domain teams can configure it in YAML by setting `refresh.mode: "soft_delete"`. It requires at least one primary key, like `full_compare`.

The deletion marker is engine-injected: two columns `is_deleted` (boolean, not null) and `deleted_at` (timestamp, nullable). This keeps the domain YAML simple, as they don't need to declare these columns. The engine handles adding them to the table schema via Terraform.

I chose this over domain-declared columns because it avoids configuration errors and keeps the interface clean. Alternatives like letting domains declare the columns would add complexity and potential mismatches.

## Trade-offs

I didn't add configuration options for column names or types, assuming `is_deleted` and `deleted_at` are standard. If domains need custom names (e.g., for compliance), I'd revisit to make them configurable.

I didn't handle cases where `deleted_at` is already set but the row is absent again — it stays as the first deletion time. If auditors need "last seen absent," I'd change to update `deleted_at` on each absence.

## Risk

The merge logic assumes `is_deleted` starts as false and `deleted_at` as null. If initial data has wrong values, it could behave unexpectedly. To harden, I'd add validation in the loader to check or reset invalid states.

The condition `target.is_deleted = false` only soft-deletes rows that were active. If a row is already deleted and absent again, it stays deleted without updating `deleted_at`. This is by design but could be a risk if requirements change.

## Follow-ups

In the next sprint, I'd add support for partitioning or clustering on `is_deleted` for query performance. Also, consider archiving old soft-deleted rows to a separate table after a retention period.

I'd implement a "hard delete" mode that permanently removes rows after soft deletion, for GDPR compliance.

## Bonus — `deploy.yaml` bug

The bug is that the `apply` job replans Terraform instead of applying the reviewed plan. This allows production to diverge silently if the plan changes between review and apply (e.g., due to external state changes).

Production impact: Changes not in the reviewed plan could be applied without approval, violating change management.

I fixed it by downloading the `tfplan` artifact in `apply` and running `terraform apply tfplan` instead of replanning.
