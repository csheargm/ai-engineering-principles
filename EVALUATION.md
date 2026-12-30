# Does the guidance earn its cost?

Use real, completed tasks in isolated checkouts at the commit before each fix. Hide the solution and reserve acceptance tests for scoring. Never deploy benchmark runs.

| Task | Independent acceptance check |
| --- | --- |
| Small UI edit | New wording is visible at the target width and the action still works. |
| Broken rich text | Formatting renders correctly in the affected view and an existing caller still works. |
| Video lag | Moving content meets the agreed latency limit without exceeding the frame loss budget. |

Set limits and a time cap before each trial. Use the same project policies, model, tools, machine and cache conditions. Compare existing optional guidance with this replacement in fresh sessions. Alternate order and repeat each pair at least three times. Keep mandatory checks identical.

Record one row per run, including failures.

    task,revision,variant,trial,elapsed_min,review_min,build_test_min,rework_min,accepted_first_try,accepted_final,regressions,user_interventions

Time from request through acceptance, including retries. Count capped failures separately and show their time. Report paired elapsed differences for successful pairs alongside acceptance counts and defects by task. Track later bug reports over the same release window. Never let a fast failure count as a win.

If small edits improve without worse acceptance or defects, try a limited rollout. If results vary, repeat with one change at a time, such as shortening instructions while keeping review policy fixed. Separate time waiting for builds from time spent on reviews. A small pilot cannot establish long-term quality.
