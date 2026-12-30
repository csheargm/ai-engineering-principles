# Why three principles?

Simplicity limits the change. Reuse keeps known behavior intact. Modularity limits who can be affected. If they conflict, check which choice makes the next realistic change easier to verify. A tiny patch copied into five callers may be more expensive than fixing one shared implementation.

## What shaped this draft

- [pstack](https://github.com/cursor/plugins/tree/main/pstack) emphasizes reducing unnecessary code and verifying the result. This draft leaves orchestration to the host.
- [Elemental Agent Skills](https://github.com/frankchu91/elemental-agent-skills) separates principles, goals and experiments. Here a small task can express its goal in one observable acceptance check.
- [Empirical research](https://github.com/DannyMac180/skills/tree/main/empirical-research) compares a proposal with keeping the current behavior. We use that comparison when it could change a decision.

## How to propose a rule

Show one failure it would have prevented, when it applies, and what it costs on a small change. Prefer a regression test for a repeatable defect. Keep product requirements in their own project. Replace overlapping instructions before adding more.
