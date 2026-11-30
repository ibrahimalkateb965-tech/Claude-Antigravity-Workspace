# Active context

Read [AGENTS.md](../AGENTS.md), [CLAUDE.md](../CLAUDE.md), and the project’s local context file before dispatching work. The Codex role uses **GPT-6.2 Soul**.

- Keep private workspace state, credential files, and account rosters outside the release tree.
- Boot the Brain with its home and the relevant master note. Stop at 3 files or 25 KB.
- Write short handoffs with the task, files changed, checks, and open gates. Record one PILOT line when the orchestrator closes the session.
- Assign disjoint worker ownership. Run Antigravity launcher processes sequentially on Windows and use the configured failover lane on quota exhaustion.
- Batch changes in groups of at most 4 files. Worker checks are static. Claude Code owns automated test execution and the final approval.
- Run Hook 33 only with a clean tree, a bounded rules diff, and a recorded five-gate review.
