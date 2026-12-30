# AI Engineering Principles

Help an AI coding agent deliver what the user asked for, with fewer defects and less time spent on fixes.

| Principle | Question to ask before changing code |
| --- | --- |
| **Simplicity** | What is the smallest change that solves the whole problem? |
| **Reusability** | Where does this behavior already work? |
| **Modularity** | Can we change it in one place without surprising other callers? |

**Prove the result where the user experiences it.** If a user asks for smoother video, measure delay while the picture moves. A correct frame-rate setting alone tells you little about lag.

## Try it on one change

Merge the relevant text of [AGENTS.md](AGENTS.md) into your agent's existing instructions. Copy the [guides](guides/) alongside it. Keep project-specific commands, safety checks and release policies. No tools to install.

For a label change, inspect the rendered label. For a shared component, check an existing consumer too. The cost of verification should follow the risk of being wrong.

## Does it help?

This is an experimental first edition. [Compare two runs](EVALUATION.md) before adopting it broadly. A useful rule saves more time in avoided mistakes than it costs to follow.

[Design influences](DESIGN.md) · [MIT license](LICENSE)
