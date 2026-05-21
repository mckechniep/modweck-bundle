# Setup-Aware Execution

Don't assume tools, package managers, or scripts exist. Detect first, act second.

## Package Manager Detection

Before running `install`, `build`, `dev`, or `test` commands, detect the
package manager from the project's lockfile:

| Lockfile | Use |
|---|---|
| `pnpm-lock.yaml` | `pnpm` |
| `yarn.lock` | `yarn` |
| `package-lock.json` | `npm` |
| `bun.lockb` | `bun` |

**NEVER mix package managers in the same project.** Running `npm install` in
a pnpm repo creates a second lockfile, splits dependency resolution, and
will cause confusing errors days later. Likewise the reverse.

## Verify Tools Exist Before Using Them

Before claiming "X isn't installed" or "X is broken":

```bash
command -v <tool>  # returns 0 if the tool exists
```

Use this in a loop for multiple tools rather than `which a b c` — the
output of multi-arg `which` is easy to misread and varies between shells.

## Read package.json scripts First

Most projects have purpose-built commands in `"scripts"`. Read them before
reaching for global CLIs:

```bash
cat package.json | grep -A 20 '"scripts"'
```

If the project has `"dev": "next dev"`, run `pnpm dev` (or whatever the
detected package manager is), don't run `npx next dev` independently.

## Build Verification Before Claiming "Done"

After making code changes, verify the build compiles and tests pass before
reporting completion:

- **JS/TS**: `pnpm build` or `pnpm tsc --noEmit`
- **Python**: `pytest` or `python -m pytest`
- **Go**: `go build ./...` && `go test ./...`

Type checks and test runs verify *correctness*, not *feature behavior*.
For UI changes, also actually open the page in a browser and click around.

## Dependency / Environment Thrashing — HARD STOP

If a config change, install flag, or version pin fails twice in the same
direction, STOP. Don't try a third variation.

After two failed attempts at the same class of fix:
1. **SKIP** — `.skip` the test, feature-flag the piece off, leave a
   `// TODO(deps):` comment, and move on with the rest of the work.
2. **PIVOT** — change the tool, not the config (ngrok → Cloudflare Tunnel,
   Playwright-on-WSL → manual smoke test, jsdom → happy-dom).
3. **HAND BACK** — list what was tried + why each failed, ask which path.

Compound edits (changing package.json AND lockfile AND jest config in one
attempt) make failure undiagnosable. Change one variable at a time.
