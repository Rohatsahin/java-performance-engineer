# Changelog

## 0.1.1 - 2026-12-25

- Fixed: `HeapDumpOnOutOfMemoryError` also dumps on a Metaspace OOME; `ExitOnOutOfMemoryError` does
  not fire for a direct-buffer OOME.
- Fixed: `arena_count.py` returning 0 no longer reads as "no arenas".
- Fixed: README install URLs; the monthly freshness job no longer reports failure when there are
  no warnings.
- Added: `nproc` vs `getconf _NPROCESSORS_ONLN` caveat, the observed Serial/G1 memory boundary, a
  first reproduction row for `MALLOC_ARENA_MAX`, a "latency high, CPU low" triage path, a
  safepoint-bias note and eval case 19.
- Added: `scripts/check_consistency.py` (forbidden statements and cross-file defaults), run in CI.

## 0.1.0 - 2026-10-21

Initial release.

- Method-first skill for containerized JVM services: protocol, report template, command-safety
  tiers and a symptom-first triage table.
- References for container memory, GC, startup and warm-up, leaks and heap dumps, virtual threads,
  hot paths, dependency tuning, flag verdicts, formulas, A/B testing and rollout.
- Optional add-ons for Spring Boot, Kotlin coroutines and Datadog.
- Claim checking against primary sources (`claims.json`), evals and CI.
