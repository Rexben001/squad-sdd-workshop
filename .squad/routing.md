# Work Routing

How to decide who handles what.

## Routing Table

| Work Type | Route To | Examples |
|-----------|----------|----------|
| Spec-kit workflow (any phase) | Spec-Kit Expert | "start the spec", "run specify", "generate tasks", "drive the workflow" |
| Architecture / plan-phase design | Planner | "plan the app", "how should this be structured", plan phase of spec-kit |
| Writing code from tasks.md | Implementer | "implement the tasks", "build the CLI", "write the code" |
| Quick happy-path verification | Tester | "does it run?", "smoke test it", "verify the demo works" |
| Routine ops / bookkeeping | Admin | "tidy up", "housekeeping", lightweight routine chores |

### Workflow Gating (hard rules)

1. **Spec-kit is mandatory.** No work happens outside the spec-kit workflow. The Spec-Kit Expert owns and drives `constitution → specify → plan → tasks → implement`.
2. **No planning before specs exist.** The Planner does not start until a spec is produced.
3. **No code before tasks exist.** The Implementer does not start until `tasks.md` exists.
4. **Use `clarify` only when a spec is genuinely ambiguous. Skip `analyze`.**
5. **Definition of done:** app runs and the happy path works end-to-end — no gold-plating.
6. **Tester runs one quick happy-path smoke test only** — no edge cases, no coverage chasing.

## Issue Routing

| Label | Action | Who |
|-------|--------|-----|
| `squad` | Triage: analyze issue, assign `squad:{member}` label | Lead |
| `squad:{name}` | Pick up issue and complete the work | Named member |

### How Issue Assignment Works

1. When a GitHub issue gets the `squad` label, the **Lead** triages it — analyzing content, assigning the right `squad:{member}` label, and commenting with triage notes.
2. When a `squad:{member}` label is applied, that member picks up the issue in their next session.
3. Members can reassign by removing their label and adding another member's label.
4. The `squad` label is the "inbox" — untriaged issues waiting for Lead review.

## Rules

1. **Eager by default** — spawn all agents who could usefully start work, including anticipatory downstream work.
2. **Scribe always runs** after substantial work, always as `mode: "background"`. Never blocks.
3. **Quick facts → coordinator answers directly.** Don't spawn an agent for "what port does the server run on?"
4. **When two agents could handle it**, pick the one whose domain is the primary concern.
5. **"Team, ..." → fan-out.** Spawn all relevant agents in parallel as `mode: "background"`.
6. **Anticipate downstream work.** If a feature is being built, spawn the tester to write test cases from requirements simultaneously.
7. **Issue-labeled work** — when a `squad:{member}` label is applied to an issue, route to that member. The Lead handles all `squad` (base label) triage.
