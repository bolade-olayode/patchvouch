# Provider feasibility

## Scope

Local manual probes on 1–2 December 2026 used an Intel Mac running Ventura 13.7.8, Codex CLI 0.172.0 and Antigravity CLI 1.5.21. These observations cover those versions, accounts with access to the relevant models, and the specific file operations exercised.

## Evidence

| Probe | Result |
| --- | --- |
| Planning provider | Codex reused its ChatGPT sign-in and emitted the expected message as a JSON event with exit code 0. |
| Implementation provider | The official Antigravity CLI reused its interactive Google sign-in for a headless JSON response. Model selection required a name accepted by the installed CLI. An invalid selection returned an error with exit code 1. |
| Read-only command sandbox | Under the Codex read-only profile a fixture read succeeded. Creating a file was denied and the host confirmed the target was absent. |
| Allowed edit | With Antigravity workspace edits and sandbox enabled, a file was created in a disposable Git repository. The host checked its exact bytes and Git status. |
| Denied edit | A write immediately outside the workspace produced a write_file entry in denied_actions. The process returned SUCCESS and exit 0. The host confirmed the file was absent. |
| Process failures | A Python probe rejected malformed JSON from a child that exited 0. A separate stalled child hit the configured timeout. |

## Design consequences

Inspect actual files and independent verification results before accepting a task. Treat denial of a required action as blocked. Ordinary CI should reproduce failure cases with fake providers and should never require personal credentials.

The subscription-first Google candidate is Antigravity CLI. Existing consumer Gemini CLI sign-in was retired. Provider-managed credit fallback may be unknown to the orchestrator. Stop on quota exhaustion and require an explicit choice before changing billing routes. [Google deprecation notice](https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals) · [Antigravity terms](https://antigravity.google/terms)
