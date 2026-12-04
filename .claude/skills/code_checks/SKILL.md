---
name: code_checks
description: Run ruff, ty and pytest to check the code. Use once you are done with an implementation task, before reporting it as finished.
---

# Code checks

After finishing an implementation task, run these checks from the animation/ folder, in order:

```bash
uv run ruff check .
uv run ruff format .
uv run ty check .
uv run pytest -m "not integration"
```

## Instructions

1. Run each command and read the output.
2. Fix any lint errors and type errors the checks report in the code you wrote.
3. Re-run the linting all of them pass. Re-run `ruff check` after `ruff format` if files were changed.
4. Escalate errors from pytest, do not fix them 
5. Briefly summarize the state of each check, one short line per check.

## Rules

- Do not suppress errors with `# noqa`, `# type: ignore` or config changes unless the user explicitly asks.
- Do not modify the checks to make them pass.
- Keep edits minimal and limited to what the checks flag.
