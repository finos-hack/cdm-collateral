```yaml
id: task-konspekt-kit-refresh-2026-12-20
type: task
title: Refresh the vendored konspekt kit from konspekt main (binding-audit pre-push gate)
status: resolved
review: accepted
provenance:
  conversationId: konspekt-kit-refresh-2026-12-20
  sourceRef: ni:///sha-256;csTzl-WCe0JrVS9mtqv4Xt3C0X0mGNpNfawy_LgaJbc
  timestamp: 2026-12-21T03:08:26Z
  confidence: 0.8
createdAt: 2026-12-21T03:08:26Z
updatedAt: 2026-12-21T03:15:30Z
```
# Task: Refresh the vendored konspekt kit from konspekt main (binding-audit pre-push gate)

Under [[goal-test-konspekt-adoption]]. Follows [[task-konspekt-kit-refresh]].

Scope: bring this repository's projections of the konspekt kit up to konspekt `main` (`2a330de`), on branch
`konspekt-kit-refresh-2026-12-20`, landed by a PR.

- `node setup/init.mjs --add claude-code --force`, `--add conformance --force`, `--add notify --force` and
  `--vendor-persona engineer`. New: `.claude/hooks/require-bound-push.sh` with its `.claude/settings.json` entry, and
  `.githooks/pre-push` (konspekt PRs #136 and #137): both run the binding audit before a push. `core.hooksPath` is
  already `.githooks` in this clone. Updated: `.konspekt/lib/binding-audit.mjs` (`.githooks/pre-push` counts as kit),
  `.konspekt/lib/review-units.mjs` (ForgeError refactor), the engineer persona's AGENTS.md and SPEC.md (conformance and
  verification runs exempt from command provenance), and the three konspekt workflows (checkout@v7, setup-node@v7,
  Node 24).
- `.konspekt/OPERATING.md` takes the seed template's push-gate wording.
- Keep `.github/workflows/konspekt-conformance.yml`'s PR-only trigger (task-ci-actions-minutes; project owner,
  2026-12-20). `init.mjs --check` reports that one file as drifted, by design.
- Files whose drift was line endings only are left unchanged.

**Done 2026-12-20** in `0c34f9f`, pushed on branch `konspekt-kit-refresh-2026-12-20`. Checks: `validate.mjs` 0 errors,
binding audit clean, `init.mjs --check` drift only in `konspekt-conformance.yml` (by design). Both pre-push hooks ran on
the branch push and allowed it.

**Accepted** by the project owner on 2026-12-21 (source `ni:///sha-256;dNSIUSy90HM2i6rJLlLzK7xkQ62epRx87B6qpqsQrPQ`), with its decomposes edge.

**Resolved 2026-12-21** by the project owner (source `ni:///sha-256;9Y6J0t625HI4LWXO6jcDwuwUS8jOnEJK1YBGBlj8JJA`): PR #103 merged into `main` (`08d263a`).
