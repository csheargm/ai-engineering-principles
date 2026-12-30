# AI Engineering Principles

Identify what the user should be able to do after this change and what must keep working. Resolve material ambiguity before making an irreversible choice.

Find the nearest working example and its tests. Reuse a compatible implementation. Keep the change in the module that owns the behavior. Avoid unrelated cleanup and speculative abstractions.

Exercise the requested outcome. For a bug, show the failure before the fix when feasible and keep a regression check. Surface failures. Inspect the diff and report what worked, what you tested and any gap.

Use extra guidance only when relevant.

- Shared interfaces, stored data or permissions → [boundaries](guides/boundaries.md)
- Speed claims or competing designs → [evidence](guides/evidence.md)

Follow the project's required checks. For a routine local edit, stop once the outcome is verified. Skip optional reports, review rounds and planning documents.
