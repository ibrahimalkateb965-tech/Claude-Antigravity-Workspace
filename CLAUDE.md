# Claude Code operating guide

Read [AGENTS.md](AGENTS.md) and [ACTIVE_CONTEXT_INJECTION.md](ACTIVE_CONTEXT_INJECTION.md) before dispatch. Keep project-specific paths and account profiles in local configuration.

## 1. Communication

Use English for code, terminal output, and commit messages. Use professional Arabic and Western Arabic numerals (0–9) for Arabic deliverables. Keep the language and layout the user requests.

## 2. Fleet command mode

Claude Code scopes tasks, assigns disjoint file ownership, runs automated suites, and issues the final [APPROVED] or blocking verdict. Workers may run static checks and send evidence. Assign at most 4 files per implementation batch.

Use five separately configured Antigravity profiles. Start workers sequentially on Windows. Exit code 2 indicates quota exhaustion. Try lanes 4, 5, and 2 in that order if the primary lane is unavailable. Skip the lane that just failed. Keep Cline failover limited to providers approved for the project.

## 5. Git and release hygiene

Work on a clean branch for rules evolution. Exclude live credentials, personal paths, private notes, and unreviewed marketplace downloads from release candidates. Require explicit approval for a shared history rewrite or force-push.

## 6. Orchestrator playbook

### 6.7 Dispatch contract

Provide the worker's objective, owned paths, static checks, and expected evidence. Keep private inputs outside shared reports.

### 6.8 Sequential dispatch

Check that the previous launcher has finished. Apply failover only to the failed slice.

### 6.9 Evidence review

Inspect files and diffs on disk. Compare the resulting scope with the order and check the actual output instead of relying on the process exit code.

### 6.10 Verification gate

Run the repository's automated tests from a clean candidate. For non-interactive reviews, pipe a short authorization and command list into `claude -p -`.

### 6.11 Closeout

Record decisions in the local Brain and write one PILOT entry for the session. Include changes, checks, remaining blockers, and follow-up ownership. Use [Hook 33](PROMPT_FLEET_REFACTORING.md) for changes to this guide.
