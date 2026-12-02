# Project status

## Completed

Phase 0 established that the two candidate CLIs support local headless calls with the developer's existing sign-in. The [probe results](phase-0.md) include a workspace write, two permission denials, and process failures.

Phase 1 provides Python packaging, the help and version commands, a locked contributor environment, and offline CLI tests. The CI workflow checks pull requests without contacting a model provider.

## Next small tasks

- Specify the minimum planning response and a fixture for invalid output.
- Add a fake implementation provider that reports a denied write with exit zero.
- Define which outcome blocks progression to review. Test that transition before connecting either live CLI.

The first end-to-end proof will use a disposable repo and a protected acceptance test. Installation on end-user machines, live adapter compatibility, cancellation of child process trees, review of untracked files, and billing controls across providers need further work.
