# Optimistic Locking For Resource Updates

Apply this contract when a stale user edit must not overwrite another change; not every update needs
optimistic locking. Always use a non-null, server-owned integer `version` column. Reuse a suitable
column or add one through the project's schema migration workflow. Never use `updated_at` or another
timestamp as the token. Initialize the version on creation and expose it as `version` on reads and
successful updates. Require the last-read
`lastKnownVersion` on protected update bodies, including PATCH; validate it before mutation. Preserve
established version field names where changing them would break clients. Creates do not require this
precondition.

## Perform One Conditional Write

Keep the version comparison inside the database update alongside resource identity, ownership/tenant
scope, and applicable domain predicates. Bind all values; never interpolate request values into SQL.
An earlier read may establish authorization or domain rules, but cannot replace the atomic comparison.

```sql
-- PostgreSQL example with schematic bound parameters.
UPDATE resources
SET name = :name,
    version = version + 1
WHERE id = :id
  AND tenant_id = :authorizedTenantId
  AND version = :lastKnownVersion
RETURNING version;
```

Here `authorizedTenantId` comes from verified authorization. Whitelist writable fields and bind
`lastKnownVersion` only as a precondition. Never spread the whole request body into a persistence update.

| Database outcome | Required behavior |
| --- | --- |
| Exactly one row updated | Continue normally; return the persisted resource's new token. |
| Zero rows updated | Return HTTP 409 using the ordinary failure envelope and a safe refresh instruction. |
| Unexpected database error or multiple rows updated for one resource | Treat as an internal failure; never mislabel it as a stale-token conflict. |

Use the database's affected-row count or returned-row result, not a separate existence check, as proof
of success. Never retry a failed write without its token predicate, silently fetch a new token to
overwrite newer changes, or emit success side effects after a failed match. Keep related database writes
in the same transaction so a conflict rolls back the entire operation. Do not add an explicit transaction
solely for one optimistic write or combine optimistic and pessimistic locking for the same operation.
If a single-write operation requires a transaction for a separate invariant, surface that requirement.

Zero matches alone do not prove another update occurred: the resource may be deleted, inaccessible, or
fail another predicate. Preserve established authorization and not-found handling, including non-disclosure
policy. For an authorized update that fails the token precondition, use a conflict message such as
"This resource was updated elsewhere. Refresh it and try again." Clients must refresh and reconcile
their edits before resubmitting, rather than automatically replaying the stale patch.
Update the client cache with the persisted new token before submitting subsequent edits. Do not share a
token across unrelated operations unless they genuinely belong to the same concurrency boundary.

## Preserve An Exact, Increasing Version

- Validate the version against the column's integer range. Preserve its exact value through reads,
  JSON, client storage, validation, binding, and comparison. In JavaScript, use decimal strings for
  versions whose column range exceeds safe integers; validate their syntax and bounds without coercing
  them to numbers.
- Every writer affecting the protected concurrency boundary must advance the version atomically,
  including background jobs, administrative writes, and no-op updates. Choose a range that can handle
  the expected lifetime write count; never reset, wrap, or reuse a version within that boundary.

## Migrate Existing Timestamp Preconditions

Include a non-null version backfill in the project migration and make all relevant writers advance it
before exposing versions to clients. Applying the migration to a live database is a separate rollout
step that follows the project's deployment process. Coordinate the API cutover with consumers:
expose versions on reads first, have clients refresh to obtain one, and retire the legacy contract
after migration. Preserve any legacy precondition
during an explicit compatibility period; a version-protected update must never fall back to a timestamp.

## Verification Scenarios

Verify behavior through the real persistence boundary, not only mocked query calls:

1. A matching version updates one authorized resource and returns its exact persisted new version.
2. A stale version returns 409, leaves persisted fields unchanged, and produces no success side effects.
3. Two concurrent updates using the same version have exactly one winner. Check rapid and no-op
   updates too: each accepted write advances the version and the previous version cannot be reused.
4. Missing, null, fractional, out-of-range, or incorrectly represented versions fail validation.
   Valid versions retain their exact integer value through a full round trip.
5. Missing/deleted resources and unauthorized or cross-tenant attempts retain the existing safe policy;
   database failures remain internal errors and transactional related writes roll back on conflict.
