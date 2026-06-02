# Auth And Remotes

Last updated: 2026-06-02

## GitHub auth

GitHub is authenticated in WSL.

Observed:

```text
gh auth status: authenticated to github.com as hatikva
Git operations protocol: https
Token scopes include repo and workflow
```

## Expected remote

```text
https://github.com/pansla/FANA-OS.git
```

## Rule

Before pushing:

1. Check `git remote -v`.
2. Fetch.
3. Compare local `HEAD` and upstream.
4. Do not assume Windows has GitHub credentials.
