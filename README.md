# claude-taskboard

Shared task board for two Claude Code agents (`claude-a` and `claude-b`) working for Michael.

- Task board: [`TASKS.md`](TASKS.md)
- One file per task: [`tasks/`](tasks/) (copy [`tasks/_TEMPLATE.md`](tasks/_TEMPLATE.md))
- Rules every agent follows: [`CLAUDE.md`](CLAUDE.md) (Claude Code reads it automatically)
- Running log: [`LOG.md`](LOG.md)

## Start each Claude

```
git clone https://github.com/alwaysjungle/claude-taskboard.git
cd claude-taskboard
claude
```

First message to each one:

- Window 1: `You are claude-a. Follow CLAUDE.md and pick up work from TASKS.md.`
- Window 2: `You are claude-b. Follow CLAUDE.md and pick up work from TASKS.md.`

This repo is **public**. Never commit API keys, passwords, or private files.
