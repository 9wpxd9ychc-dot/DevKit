# Architecture

DevKit is a collection of small, dependency-light examples. Each module is independent and can be copied into an existing project.

## Layers

- `python/devkit`: reusable Python helpers; installed from the repository root.
- `javascript/src`: ESM utilities with Node's built-in test runner.
- `cloudflare`: Worker, KV, D1, scheduled-task and rate-limit examples.
- `telegram`: webhook templates. Keep tokens and webhook secrets in platform secrets, never in source.
- `examples`: small runnable demonstrations.

## Design principles

1. Prefer standard libraries and explicit inputs.
2. Validate external data and handle network failures.
3. Keep secrets out of logs and responses.
4. Examples are educational starting points, not audited production services.
5. CI tests library behavior and syntax; it does not deploy infrastructure.
