# Copilot Setup Knowledge Base

This repository is the canonical, version-controlled home for foundational Copilot guidance, agents, skills, and hooks. Start Copilot sessions that should use this configuration from this repository.

## Working principles

- Keep guidance concise and add scoped instructions only when a clear need exists.
- Do not copy private source code, credentials, tokens, or other sensitive material into this repository.
- Update curated context only when there is a concrete, verified change worth carrying forward.
- For every code change, PR review, CI/deployment workflow, or release task, apply the `security-release-readiness` skill before proceeding. Scale the checklist to risk, mark inapplicable controls with a reason, and report evidence and gaps. Verify enforcement in the relevant repository, CI, or deployment configuration rather than assuming guidance enforces it.

## Changes and investigations

- Before creating a code-change branch or worktree, fetch the latest base (`upstream/<default-branch>` when an upstream remote exists; otherwise `origin/main`) and base the work on that remote ref, not a stale local branch. If the remote base advances or conflicts with requested changes, treat the latest remote version as authoritative and reconcile without overwriting it. Keep changes reviewable; do not create local commits without the user's explicit confirmation.
- Before creating a local commit (only after explicit user confirmation), fetch and sync the work branch with the latest `upstream/main`, or `origin/main` when no upstream remote exists. Treat remote `main` as authoritative when resolving conflicts.
- Keep sessions and responses concise. For investigations and technical spikes, include a diagram whenever feasible. When illustrating examples, solutions, data flows, or workflows, use ASCII diagrams by default and ground them in concrete examples; an HTTP-flow diagram, for example, should show components, representative request/response payloads, and how data moves between them.

## Session status

- `.github/hooks/session-lifecycle.json` initializes per-session status data and captures a short display title from the first user prompt.
- The custom status line shows Copilot's session name when set; otherwise it shows that first-prompt title as a suggested label. Use `/rename` to persist a Copilot session name.
- The custom status line shows the session name and token counts; the built-in footer shows session AI credits and account plan usage. The CLI does not document the `cost` field's currency, so it is displayed without a dollar sign.
- Copilot's `statusLine` setting is personal rather than repository-overridable. This repository's setup instructions are in `.github/scripts/README.md`.

## Repository map

- `.github/instructions/`: scoped Copilot instructions.
- `.github/agents/` and `.github/skills/`: purpose-specific reusable agents and skills.
- `.github/hooks/` and `.github/scripts/`: session hooks and status-line helpers.
