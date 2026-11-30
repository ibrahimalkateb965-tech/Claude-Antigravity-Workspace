# Codex operating guide

Codex uses **GPT-6.2 Soul** for algorithmic work, refactoring, parsing, and static review. Start with [AGENTS.md](AGENTS.md) and [ACTIVE_CONTEXT_INJECTION.md](ACTIVE_CONTEXT_INJECTION.md).

- **[C-21] Verification.** Claude Code runs automated test suites and issues the final approval. Codex may run static, syntax, configuration, and secret checks.
- **[C-78] Batching.** Change at most 4 files per batch. Report affected paths, exact static checks, and open gates.
- **Rule 50.** Use the numerals 0–9 in Arabic deliverables and preserve RTL.
- **Rule 51.** Use generic test fixtures and templates. Keep client records out of release artifacts and cross-project caches.
- **Hook 31.** Use assigned ownership, inspect the worker's on-disk evidence, and preserve local changes outside the task scope.
- **[C-102] Handoff.** Name paths and revisions, state which checks ran, and identify actions awaiting the orchestrator. Keep the handoff free of credentials and personal data.
