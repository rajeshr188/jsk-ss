# Architecture Decision Records

ADRs record significant, hard-to-reverse architectural decisions. They are not a log of routine implementation choices. Use sequential names and document context, decision, and consequences.

- [ADR-0019: Validated-tree CI promotion](ADR-0019-validated-tree-ci-promotion.md)
  records the accepted guarded reuse of complete PR validation for identical merged source,
  preserving image scans and the full-suite fallback.
- [ADR-0018: Small single-host PostgreSQL](ADR-0018-small-single-host-postgresql.md)
  records the owner-authorized cost and capacity evaluation. Production now
  uses the single-host profile described in the [deployment guide](../PRODUCTION_DEPLOYMENT.md).
