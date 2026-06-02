# Known Constraints

Last updated: 2026-06-02

## WSL-only GitHub auth

GitHub CLI and git auth are configured in WSL. Do not assume Windows has the same credentials.

## Container-first preference

Do not install dependencies directly on the host by default.

Prefer:

- existing tools already present
- Podman containers
- repo-declared container or compose workflows

## Missing host tools observed

```text
rg: not installed during AI_NATIVE_GITHUB onboarding
sqlite3: not installed during AI_NATIVE_GITHUB migration validation
```

Fallbacks used:

- `find`, `grep`, and `sed` when `rg` is missing
- Rust SQLite tests or containerized SQLite when `sqlite3` is missing

## Rootless Podman caution

Rootless Podman bind mounts may not be writable by container users.

If a service needs persistent writable state, prefer a Podman named volume unless the repo explicitly requires a bind mount.
