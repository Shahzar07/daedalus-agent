# Langfuse Observability Plugin

This plugin ships bundled with Daedalus but is **opt-in** — it only loads when
you explicitly enable it.

## Enable

Pick one:

```bash
# Interactive: walks you through credentials + SDK install + enable
daedalus tools  # → Langfuse Observability

# Manual
pip install langfuse
daedalus plugins enable observability/langfuse
```

## Required credentials

Set these in `~/.daedalus/.env` (or via `daedalus tools`):

```bash
DAEDALUS_LANGFUSE_PUBLIC_KEY=pk-lf-...
DAEDALUS_LANGFUSE_SECRET_KEY=sk-lf-...
DAEDALUS_LANGFUSE_BASE_URL=https://cloud.langfuse.com   # or your self-hosted URL
```

Without the SDK or credentials the hooks no-op silently — the plugin fails
open.

## Verify

```bash
daedalus plugins list                 # observability/langfuse should show "enabled"
daedalus chat -q "hello"              # then check Langfuse for a "Daedalus turn" trace
```

## Optional tuning

```bash
DAEDALUS_LANGFUSE_ENV=production       # environment tag
DAEDALUS_LANGFUSE_RELEASE=v1.0.0       # release tag
DAEDALUS_LANGFUSE_SAMPLE_RATE=0.5      # sample 50% of traces
DAEDALUS_LANGFUSE_MAX_CHARS=12000      # max chars per field (default: 12000)
DAEDALUS_LANGFUSE_DEBUG=true           # verbose plugin logging
```

## Disable

```bash
daedalus plugins disable observability/langfuse
```
