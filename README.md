# Geology AI Marketer assignment

This repo gets you the data for the assignment. The assignment itself, and
what to send us, is in the brief we emailed you.

You need **Claude Code, Codex, or a similar AI agent** running on your
computer (or in a sandbox that has internet access). The web versions of
ChatGPT or Claude will not work for this step.

## 1. Get the skill

Pick whichever is easier.

**Ask your agent.** Open Claude Code or Codex and say:

> Install the skill from https://github.com/finigami/ai-marketer-assignment

**Or do it by hand.** Download this repo (green **Code** button, then
**Download ZIP**) and unzip it.

- Claude Code: copy the `skills/assignment-data` folder into `~/.claude/skills/`.
- Codex: open the unzipped folder in Codex. It reads `AGENTS.md`.

## 2. Pull the data

Ask your agent:

> Pull the assignment data. My email is you@example.com

Use the email you applied with. You will get a folder called
`assignment-data` with three CSV files. [DATA.md](DATA.md) explains what is in
each one.

If you would rather skip the agent for this step, you can run the script
yourself: `python3 skills/assignment-data/fetch.py you@example.com`

## Stuck?

Getting this working is part of the assignment, so try first. If you are
truly stuck, write to us and say what you tried.
