# Try one task

Use a disposable branch. Copy AGENTS.md, LICENSE and guides/ into docs/ai-engineering/ from one pinned revision. Record its commit alongside the files.

Add this line once to the existing project instructions.

> Read docs/ai-engineering/AGENTS.md once per task. Resolve its guide links relative to that file. Preserve required project checks and release policies.

| Client | Instruction location |
| --- | --- |
| Codex | AGENTS.md |
| Claude Code | CLAUDE.md |
| Cursor | An always-applied project rule |
| GitHub Copilot | .github/copilot-instructions.md where supported |

For other clients, supply the core as task context. Verify that a fresh session can identify the core and open a guide before relying on it. Client support varies.

Compare one task against the same starting revision without the added instructions. Include correction time and required checks. If it slows down or introduces a defect, investigate before expanding. Discard the trial branch to remove the integration.

Upgrade by reviewing a pinned revision change. Keep the previous revision available for rollback.

## Optional Codex sync

From the approved release folder, run `python3 sync.py /path/to/project` on a working branch. Review the root AGENTS.md and docs/ai-engineering/ changes and commit them together. Python 3.9+ is needed only for this command. Existing instructions are preserved. Check any existing reference manually.

Run the same command from a newer approved release to upgrade. The VERSION file records the edition and content fingerprint. Local changes to the managed copy block upgrades. Revert the integration commit to roll back. No background process, network fetch or telemetry runs during development.
