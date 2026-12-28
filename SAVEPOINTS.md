# SAVEPOINTS — Uttarakhand Atlas finalisation

| Timestamp | Path | File count | State | Reason |
|---|---|---|---|---|
| 2026-12-28 13:46 | (none taken at P2 end) | 42 | End of Phase 2 research and merge | No snapshot was taken before finalisation; reconstructed from the unchanged P2 files |
| 2026-12-28 16:13:22 | `C:\kumaon_snapshots\pre-final-20261228-161322` | 44 | Pre-finalisation, before QA1/QA2 output landed and before any finalisation edits | Authoritative rollback point for the finalisation pass |
| 2026-12-28 16:49:09 | `C:\kumaon_snapshots\final-phase1-20261228-164909` | 75 | Final deliverable state (12/14 gate PASS; QA1 hung, B10) | Final savepoint for the acceptance gate |

## Snapshot hygiene
An initial in-repo snapshot (`C:\kumaon\_snapshots\pre-final-20261228-160349`) recursed into itself because the destination sat inside the source. It was removed (17,278 duplicate files / 459 MB) and replaced by the out-of-tree snapshot above. `_snapshots` no longer exists under `C:\kumaon`.

## Savepoint policy
- Snapshots are written to `C:\kumaon_snapshots\` (outside the repository root) to avoid recursive copies.
- The final savepoint will be written here after the acceptance gate is checked and will be named with its exact timestamp.
