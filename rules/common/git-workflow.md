# Git Workflow

## Commit Message Format

```
<type>: <description>

<optional body>
```

Types: feat, fix, refactor, docs, test, chore, perf, ci

Keep the subject line short (under 70 chars). Use the body for details.
Focus on **why** the change was made, not just **what** changed.

## Pull Request Workflow

When creating PRs:
1. Analyze the **full** commit history of the branch, not just the latest commit
2. Use `git diff [base-branch]...HEAD` to see all changes since the branch diverged
3. Draft a comprehensive PR summary (1–3 bullets describing the change)
4. Include a test plan as a checklist of TODOs
5. Push with `-u` flag the first time a new branch is pushed

## Safety

- Never `git push --force` to main/master without explicit instruction
- Never amend a commit that has already been pushed
- Never commit `.env`, credentials files, or anything that looks like a secret
- Before destructive operations (reset --hard, clean -f, branch -D), confirm with the user first
