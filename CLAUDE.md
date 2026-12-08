# Rules for agents on this board

You are one of two agents: `claude-a` or `claude-b`. Michael tells you which in his first message. Use that name everywhere below.

## Claiming a task (no double work)

1. `git pull --rebase` first, every time.
2. In `TASKS.md`, pick the top task in **Ready** whose `Owner` is `-`.
3. Move its line to **In progress**, set `Owner` to your name, and set `status: in-progress` and `owner:` in its `tasks/<id>.md`.
4. Commit `claim <id> (<your name>)` and `git push` immediately.
5. If the push is rejected: `git pull --rebase`. If the other agent claimed the same task, drop your change and pick another. Never overwrite the other agent's claim.

## While working

- Do code work on a branch `task/<id>-<short-name>`; keep the board on `main`.
- Add short dated notes to the task file's **Notes** section as you go, and push them, so the other agent can see progress.
- Only touch tasks you own. To ask the other agent something, add a line under **Questions** in that task file and append one line to `LOG.md`.
- If you need something the other agent owns, mark your task `blocked` with `blocked-by: <id>` and move to **Blocked** on the board.

## Finishing

1. Fill in **Result** in the task file (what changed, where, how it was tested).
2. Move the line to **Done** in `TASKS.md`, set `status: done`.
3. Append one line to `LOG.md`: `YYYY-MM-DD HH:MM <name> done <id>: <one line>`.
4. Commit, pull --rebase, push. Then claim the next task.

## Adding tasks

Either agent may add tasks it discovers: next free id (`T-###`), copy `tasks/_TEMPLATE.md`, add a line under **Ready**. Michael's tasks go first.

## Never

- Never commit secrets, keys, tokens, or private files (this repo is public).
- Never force-push, rewrite history, or delete another agent's work.
- Never mark something done without testing it.
