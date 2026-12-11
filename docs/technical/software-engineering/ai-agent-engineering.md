# AI Agent Engineering & Governance

I design the working environment for coding agents (Claude Code and Codex): how a project keeps its memory on disk instead of in the chat, which rules an agent always follows, what it may and may not do, and how the same system behaves on both clients. I do this as one author, on about thirty of my own repositories, for over six months.

The evidence is mainly my project template: versioned memory, always-on rules with a measured size budget, system skills, mechanical checks for rules that would otherwise be violated silently, and commits that stay manual. I have also built a tutoring system on Claude Code subagents, now paused. This is personal practice, not agents deployed for customers.

## Tools and technologies

Claude Code, Codex, Model Context Protocol (MCP), Python, PowerShell, Markdown, Git, git-filter-repo, SSH, GitHub CLI, Anki.

## Where it shows

### Personal projects

- [spanish-learning](https://alesop95.github.io/projects/en/personal/spanish-learning/) (07/2026, paused): A Spanish tutoring system built on Claude Code with three subagents (tutor, retriever, examiner), slash commands and a local knowledge base. One lesson was delivered; the live Anki link is not active. The project is stopped.
- [template-claude-developing](https://alesop95.github.io/projects/en/personal/template-claude-developing/) (06/2026 - ongoing): A portable system I wrote alone: memory and decisions versioned in the repository, always-on rules under a measured size budget, 21 system skills, hooks, a Claude Code to Codex parity matrix, manual commits. About thirty repositories use it. 365 commits since June 2026.

### Earlier work

*From work documents that predate the project repositories; no public page to link.*

- (2026) I studied how to turn the company RAG assistant into a Model Context Protocol client, comparing local models on the reliability of tool calling. This was a study document, with no change applied to the system.
