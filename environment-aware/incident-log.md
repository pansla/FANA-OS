# Incident Log

Newest entries first.

## 2026-06-02: Environment awareness adopted

Context:

This repo adopted the `environment-aware/` pattern from `pansla/ENVIRONMENT_AWARENESS`.

Resolution:

Future agents should read this folder before setup, build, test, container, or GitHub commands.

Reusable rule:

If environment facts change the execution path, update this incident log before finishing the task.

## 2026-06-02: WSL is the authenticated GitHub environment

Context:

Pansla repo work is performed from WSL.

Resolution:

Use WSL for GitHub operations. Do not assume Windows has matching GitHub auth.

## 2026-06-02: Prefer containers over host installs

Context:

AI_NATIVE_GITHUB work established a container-first preference.

Resolution:

Use Podman/containerized validation when a host dependency is missing.
