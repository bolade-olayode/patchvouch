# Contributing to Patchvouch

Fork the repository, clone your fork, and create a branch for one change. Install uv, then run these commands from the project root:

```sh
uv sync --locked
uv run --locked patchvouch --version
uv run --locked ruff format --check .
uv run --locked ruff check .
uv run --locked mypy
uv run --locked pytest
uv build
```

Source lives in `src/patchvouch/`, tests in `tests/`, project status in `docs/status.md`, and architecture decisions in `docs/decisions/`. Add a decision record when a change introduces a new trust boundary or a significant architectural trade-off.

For a first contribution, pick a narrow task from the status page. Open an issue before developing a new provider or command so maintainers can discuss the contract. Small fixes can go straight to a pull request. When changing dependencies, run `uv lock` and include the lockfile change.

Use Conventional Commit style for the PR title, such as `fix: handle an empty provider response`. Describe the user-visible effect, include the checks you ran, and flag any compatibility or security implications. Maintainers review the patch and test evidence before merging. The project intends to follow Semantic Versioning when it starts publishing releases.

Ordinary tests must work offline after dependencies are installed. Use synthetic fixtures and fake providers. Keep credentials, personal quotas, local paths, and private repository content out of issues and test fixtures. Follow the [code of conduct](CODE_OF_CONDUCT.md). Contributions are distributed under the project's [MIT licence](LICENSE).
