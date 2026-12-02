# Patchvouch

Patchvouch is a Python CLI project for coordinating coding agents inside a Git repository. The goal is to let a developer approve a plan, inspect the resulting patch, and reproduce the checks before accepting a change.

**Current status:** the installable command supports help and version output. Planning, editing, verification, and review are on the roadmap. There is no public package release yet.

## Run from a checkout

Install Git and uv. On macOS with Homebrew, use `brew install uv`. From the project root:

```sh
uv sync --locked
uv run --locked patchvouch --help
uv run --locked pytest
```

Python 3.12 or newer is required. Normal development and CI use local tests without provider credentials.

## First planned workflow

1. Codex CLI reads the task and produces a plan for human approval.
2. Antigravity CLI implements the approved change in a disposable Git workspace.
3. Patchvouch runs a known acceptance check and records the files that changed.
4. Codex reviews the same patch. After at most one correction, the developer inspects the final patch and verification results.

A denied edit can produce a successful provider exit code. Phase 0 captured this behavior on a real machine. Independent verification is the project's first design constraint.

## Contribute

Start with the [contributor guide](CONTRIBUTING.md). The [project status](docs/status.md) lists the next small tasks, the [feasibility notes](docs/phase-0.md) record the provider observations, and the [foundation decision](docs/decisions/0001-python-foundation.md) explains the stack.

[Security reporting](SECURITY.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [MIT licence](LICENSE)
