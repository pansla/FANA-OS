# Ports And Services

Last updated: 2026-06-02

## Ports to check before binding

```text
3000
2222
4377
```

These ports were used during AI_NATIVE_GITHUB work:

- `3000`: Forgejo HTTP
- `2222`: Forgejo SSH
- `4377`: AgentForge HTTP

## Check commands

```sh
podman ps --format '{{.Names}} {{.Status}} {{.Ports}}'
curl -s -o /tmp/health.out -w '%{http_code}\n' --max-time 10 http://localhost:<port>/
```

## Rule

Before starting a service, check whether the planned port is already occupied or already mapped by Podman.
