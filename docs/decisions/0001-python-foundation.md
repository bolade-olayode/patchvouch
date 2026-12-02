# 0001. Use Python for the first local CLI

Status: accepted for the foundation.

The initial workflow coordinates short-lived external processes and inspects Git state. Phase 0 exercised JSON rejection and subprocess deadlines with Python's standard library on macOS. Use Python 3.12+ and uv for a small installable package, a lockfile, and reproducible contributor commands.

TypeScript would fit a future provider-SDK integration. Go would simplify distribution as a single native executable, though contributors would still need to install each provider CLI. The first proof uses subprocesses and gains little from integrating an SDK now.

Use argparse for the current help and version surface. Introduce additional runtime dependencies when a provider contract or user interaction requires them. The foundation uses pytest, Ruff, and mypy for development. Keep live providers out of normal CI. A later decision should cover per-run workspace isolation and verification.
