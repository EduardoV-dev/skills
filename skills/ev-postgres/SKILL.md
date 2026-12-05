---
name: ev-postgres
description: "Trigger: PostgreSQL schema, timestamps, transactions, or locking. Apply precision and concurrency rules with safe database updates."
license: Apache-2.0
metadata:
  author: "eduardovdev"
  version: "1.0"
---

# EV PostgreSQL

## Activation Contract

Use when implementing or reviewing PostgreSQL schemas, timestamp handling, transactions, or locking.
Apply the general and backend rules alongside this skill.

## Hard Rules

- For JavaScript applications, use `timestamptz(3)` for application-owned system timestamp columns
  across tables. Preserve existing higher-precision values and consumers until a safe migration is planned;
  do not alter PostgreSQL system catalogs. Preserve precision needed by external contracts.
- Select the simplest concurrency mechanism that preserves the invariant: standard update, atomic
  relative/conditional update, optimistic locking for stale edits, or a transaction with pessimistic
  locks when needed. Follow [the decision guidance](references/locking.md).
- For optimistic locking, always use a non-null integer `version` column; reuse a suitable column or
  add one. Never use `updated_at` as the token. Match the last-read version and increment it in the
  same update. Every writer affecting that concurrency boundary must advance it, including on no-op writes.
- Use a transaction for two or more mutations in one atomic operation. For pessimistic locking, acquire
  and hold all necessary locks in the transaction performing the protected work. Keep it short, acquire
  locks in a consistent order, configure timeouts, and retry deadlocks only when safe. Do not combine
  optimistic and pessimistic locking for the same operation; do not add a transaction solely for one optimistic write.
- Respect isolation level, constraints, authorization, existing contracts, and retry requirements;
  surface cases where this locking policy cannot protect the required invariant.

## Execution Steps

1. Inspect schema precision, existing versions, writers, transactions, and consumers before changing them.
2. Apply the [locking guidance](references/locking.md); preserve data during migrations.
3. Verify the selected strategy's concurrent behavior and rollback; for optimistic locking, verify
   version advancement on rapid and no-op writes and an exact database/client round trip.

## Output Contract

Report material migration and verification gaps. For explicit standards checks, report every evidenced finding.

## References

- [PostgreSQL locking and timestamp precision](references/locking.md)
