<p align="center">
  <img src="assets/banner.png" alt="Daedalus Agent" width="100%">
</p>

# Daedalus Agent ☤
<p align="center">
  <a href="https://shahzar07.github.io/daedalus-agent/">Daedalus Agent</a> | <a href="https://shahzar07.github.io/daedalus-agent/">Daedalus Desktop</a>
</p>
<p align="center">
  <a href="https://shahzar07.github.io/daedalus-agent/docs/"><img src="https://img.shields.io/badge/Docs-shahzar07.github.io-FFD700?style=for-the-badge" alt="Documentation"></a>
  <a href="https://discord.gg/NousResearch"><img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord"></a>
  <a href="https://github.com/Shahzar07/daedalus-agent/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License: MIT"></a>
  <a href="https://nousresearch.com"><img src="https://img.shields.io/badge/Built%20by-Nous%20Research-blueviolet?style=for-the-badge" alt="Built by Nous Research"></a>
  <a href="README.zh-CN.md"><img src="https://img.shields.io/badge/Lang-中文-red?style=for-the-badge" alt="中文"></a>
  <a href="README.ur-pk.md"><img src="https://img.shields.io/badge/Lang-اردو-green?style=for-the-badge" alt="اردو"></a>
</p>

**The self-improving AI agent built by [Nous Research](https://nousresearch.com).** It's the only agent with a built-in learning loop — it creates skills from experience, improves them during use, nudges itself to persist knowledge, searches its own past conversations, and builds a deepening model of who you are across sessions. Run it on a $5 VPS, a GPU cluster, or serverless infrastructure that costs nearly nothing when idle. It's not tied to your laptop — talk to it from Telegram while it works on a cloud VM.

Use any model you want — [Nous Portal](https://portal.nousresearch.com), [OpenRouter](https://openrouter.ai) (200+ models), [NovitaAI](https://novita.ai) (AI-native cloud for Model API, Agent Sandbox, and GPU Cloud), [NVIDIA NIM](https://build.nvidia.com) (Nemotron), [Xiaomi MiMo](https://platform.xiaomimimo.com), [z.ai/GLM](https://z.ai), [Kimi/Moonshot](https://platform.moonshot.ai), [MiniMax](https://www.minimax.io), [Hugging Face](https://huggingface.co), OpenAI, or your own endpoint. Switch with `daedalus model` — no code changes, no lock-in.

<table>
<tr><td><b>A real terminal interface</b></td><td>Full TUI with multiline editing, slash-command autocomplete, conversation history, interrupt-and-redirect, and streaming tool output.</td></tr>
<tr><td><b>Lives where you do</b></td><td>Telegram, Discord, Slack, WhatsApp, Signal, and CLI — all from a single gateway process. Voice memo transcription, cross-platform conversation continuity.</td></tr>
<tr><td><b>A closed learning loop</b></td><td>Agent-curated memory with periodic nudges. Autonomous skill creation after complex tasks. Skills self-improve during use. FTS5 session search with LLM summarization for cross-session recall. <a href="https://github.com/plastic-labs/honcho">Honcho</a> dialectic user modeling. Compatible with the <a href="https://agentskills.io">agentskills.io</a> open standard.</td></tr>
<tr><td><b>Scheduled automations</b></td><td>Built-in cron scheduler with delivery to any platform. Daily reports, nightly backups, weekly audits — all in natural language, running unattended.</td></tr>
<tr><td><b>Delegates and parallelizes</b></td><td>Spawn isolated subagents for parallel workstreams. Write Python scripts that call tools via RPC, collapsing multi-step pipelines into zero-context-cost turns.</td></tr>
<tr><td><b>Runs anywhere, not just your laptop</b></td><td>Six terminal backends — local, Docker, SSH, Singularity, Modal, and Daytona. Daytona and Modal offer serverless persistence — your agent's environment hibernates when idle and wakes on demand, costing nearly nothing between sessions. Run it on a $5 VPS or a GPU cluster.</td></tr>
<tr><td><b>Research-ready</b></td><td>Batch trajectory generation, trajectory compression for training the next generation of tool-calling models.</td></tr>
</table>

---

## Quick Install

### Linux, macOS, WSL2, Termux

```bash
git clone https://github.com/Shahzar07/daedalus-agent.git
cd daedalus-agent
./setup-daedalus.sh     # installs uv, creates the venv, installs .[all], symlinks ~/.local/bin/daedalus
daedalus                # start chatting!
```

### Windows (native, PowerShell)

> **Heads up:** Native Windows runs Daedalus without WSL — CLI, gateway, TUI, and tools all work natively. Found a bug? Please [file issues](https://github.com/Shahzar07/daedalus-agent/issues).

```powershell
git clone https://github.com/Shahzar07/daedalus-agent.git
cd daedalus-agent
uv venv .venv --python 3.11
.\.venv\Scripts\activate
uv pip install -e ".[all]"
daedalus                # start chatting!
```

Daedalus needs Git Bash available to run shell commands on Windows; if you don't already have Git, install it from [git-scm.com](https://git-scm.com). Native Windows config lives under `%LOCALAPPDATA%\daedalus`; WSL2 uses `~/.daedalus` as on Linux.

> **Hosted one-liner installer (optional):** the repo ships `scripts/install.sh` and `scripts/install.ps1`. If you host them (e.g. via GitHub Pages / Releases), users can install with `curl -fsSL <your-host>/install.sh | bash`. Until you host them, use the `git clone` path above.

---

## Getting Started

```bash
daedalus              # Interactive CLI — start a conversation
daedalus model        # Choose your LLM provider and model
daedalus tools        # Configure which tools are enabled
daedalus config set   # Set individual config values
daedalus gateway      # Start the messaging gateway (Telegram, Discord, etc.)
daedalus setup        # Run the full setup wizard (configures everything at once)
daedalus claw migrate # Migrate from OpenClaw (if coming from OpenClaw)
daedalus update       # Update to the latest version
daedalus doctor       # Diagnose any issues
```

📖 **[Full documentation →](https://shahzar07.github.io/daedalus-agent/docs/)**

---

## Skip the API-key collection — Nous Portal

Daedalus works with whatever provider you want — that's not changing. But if you'd rather not collect five separate API keys for the model, web search, image generation, TTS, and a cloud browser, **[Nous Portal](https://portal.nousresearch.com)** covers all of them under one subscription:

- **300+ models** — pick any of them with `/model <name>`
- **Tool Gateway** — web search (Firecrawl), image generation (FAL), text-to-speech (OpenAI), cloud browser (Browser Use), all routed through your sub. No extra accounts.

One command from a fresh install:

```bash
daedalus setup --portal
```

That logs you in via OAuth, sets Nous as your provider, and turns on the Tool Gateway. Check what's wired up any time with `daedalus portal info`. Full details on the [Tool Gateway docs page](https://shahzar07.github.io/daedalus-agent/docs/user-guide/features/tool-gateway).

You can still bring your own keys per-tool whenever you want — the gateway is per-backend, not all-or-nothing.

---

## CLI vs Messaging Quick Reference

Daedalus has two entry points: start the terminal UI with `daedalus`, or run the gateway and talk to it from Telegram, Discord, Slack, WhatsApp, Signal, or Email. Once you're in a conversation, many slash commands are shared across both interfaces.

| Action                         | CLI                                           | Messaging platforms                                                              |
| ------------------------------ | --------------------------------------------- | -------------------------------------------------------------------------------- |
| Start chatting                 | `daedalus`                                      | Run `daedalus gateway setup` + `daedalus gateway start`, then send the bot a message |
| Start fresh conversation       | `/new` or `/reset`                            | `/new` or `/reset`                                                               |
| Change model                   | `/model [provider:model]`                     | `/model [provider:model]`                                                        |
| Set a personality              | `/personality [name]`                         | `/personality [name]`                                                            |
| Retry or undo the last turn    | `/retry`, `/undo`                             | `/retry`, `/undo`                                                                |
| Compress context / check usage | `/compress`, `/usage`, `/insights [--days N]` | `/compress`, `/usage`, `/insights [days]`                                        |
| Browse skills                  | `/skills` or `/<skill-name>`                  | `/<skill-name>`                                                                  |
| Interrupt current work         | `Ctrl+C` or send a new message                | `/stop` or send a new message                                                    |
| Platform-specific status       | `/platforms`                                  | `/status`, `/sethome`                                                            |

For the full command lists, see the [CLI guide](https://shahzar07.github.io/daedalus-agent/docs/user-guide/cli) and the [Messaging Gateway guide](https://shahzar07.github.io/daedalus-agent/docs/user-guide/messaging).

---

## Documentation

All documentation lives at **[shahzar07.github.io/daedalus-agent/docs](https://shahzar07.github.io/daedalus-agent/docs/)**:

| Section                                                                                             | What's Covered                                             |
| --------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| [Quickstart](https://shahzar07.github.io/daedalus-agent/docs/getting-started/quickstart)                 | Install → setup → first conversation in 2 minutes          |
| [CLI Usage](https://shahzar07.github.io/daedalus-agent/docs/user-guide/cli)                              | Commands, keybindings, personalities, sessions             |
| [Configuration](https://shahzar07.github.io/daedalus-agent/docs/user-guide/configuration)                | Config file, providers, models, all options                |
| [Messaging Gateway](https://shahzar07.github.io/daedalus-agent/docs/user-guide/messaging)                | Telegram, Discord, Slack, WhatsApp, Signal, Home Assistant |
| [Security](https://shahzar07.github.io/daedalus-agent/docs/user-guide/security)                          | Command approval, DM pairing, container isolation          |
| [Tools & Toolsets](https://shahzar07.github.io/daedalus-agent/docs/user-guide/features/tools)            | 40+ tools, toolset system, terminal backends               |
| [Skills System](https://shahzar07.github.io/daedalus-agent/docs/user-guide/features/skills)              | Procedural memory, Skills Hub, creating skills             |
| [Memory](https://shahzar07.github.io/daedalus-agent/docs/user-guide/features/memory)                     | Persistent memory, user profiles, best practices           |
| [MCP Integration](https://shahzar07.github.io/daedalus-agent/docs/user-guide/features/mcp)               | Connect any MCP server for extended capabilities           |
| [Cron Scheduling](https://shahzar07.github.io/daedalus-agent/docs/user-guide/features/cron)              | Scheduled tasks with platform delivery                     |
| [Context Files](https://shahzar07.github.io/daedalus-agent/docs/user-guide/features/context-files)       | Project context that shapes every conversation             |
| [Architecture](https://shahzar07.github.io/daedalus-agent/docs/developer-guide/architecture)             | Project structure, agent loop, key classes                 |
| [Contributing](https://shahzar07.github.io/daedalus-agent/docs/developer-guide/contributing)             | Development setup, PR process, code style                  |
| [CLI Reference](https://shahzar07.github.io/daedalus-agent/docs/reference/cli-commands)                  | All commands and flags                                     |
| [Environment Variables](https://shahzar07.github.io/daedalus-agent/docs/reference/environment-variables) | Complete env var reference                                 |

---

## Migrating from OpenClaw

If you're coming from OpenClaw, Daedalus can automatically import your settings, memories, skills, and API keys.

**During first-time setup:** The setup wizard (`daedalus setup`) automatically detects `~/.openclaw` and offers to migrate before configuration begins.

**Anytime after install:**

```bash
daedalus claw migrate              # Interactive migration (full preset)
daedalus claw migrate --dry-run    # Preview what would be migrated
daedalus claw migrate --preset user-data   # Migrate without secrets
daedalus claw migrate --overwrite  # Overwrite existing conflicts
```

What gets imported:

- **SOUL.md** — persona file
- **Memories** — MEMORY.md and USER.md entries
- **Skills** — user-created skills → `~/.daedalus/skills/openclaw-imports/`
- **Command allowlist** — approval patterns
- **Messaging settings** — platform configs, allowed users, working directory
- **API keys** — allowlisted secrets (Telegram, OpenRouter, OpenAI, Anthropic, ElevenLabs)
- **TTS assets** — workspace audio files
- **Workspace instructions** — AGENTS.md (with `--workspace-target`)

See `daedalus claw migrate --help` for all options, or use the `openclaw-migration` skill for an interactive agent-guided migration with dry-run previews.

---

## Contributing

We welcome contributions! See the [Contributing Guide](https://shahzar07.github.io/daedalus-agent/docs/developer-guide/contributing) for development setup, code style, and PR process.

Quick start for contributors — clone and go with `setup-daedalus.sh`:

```bash
git clone https://github.com/Shahzar07/daedalus-agent.git
cd daedalus-agent
./setup-daedalus.sh     # installs uv, creates venv, installs .[all], symlinks ~/.local/bin/daedalus
./daedalus              # auto-detects the venv, no need to `source` first
```

Manual path (equivalent to the above):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
uv venv .venv --python 3.11
source .venv/bin/activate
uv pip install -e ".[all,dev]"
scripts/run_tests.sh
```

---

## Community

- 💬 [Discord](https://discord.gg/NousResearch)
- 📚 [Skills Hub](https://agentskills.io)
- 🐛 [Issues](https://github.com/Shahzar07/daedalus-agent/issues)
- 🔌 [computer-use-linux](https://github.com/avifenesh/computer-use-linux) — Linux desktop-control MCP server for Daedalus and other MCP hosts, with AT-SPI accessibility trees, Wayland/X11 input, screenshots, and compositor window targeting.
- 🔌 [DaedalusClaw](https://github.com/AaronWong1999/daedalusclaw) — Community WeChat bridge: Run Daedalus Agent and OpenClaw on the same WeChat account.

---

## Credits & License

**Daedalus Agent is a rebrand/fork of [Hermes Agent](https://github.com/NousResearch/hermes-agent) by [Nous Research](https://nousresearch.com).** All original engineering credit belongs to the Hermes Agent authors. This fork renames the product to Daedalus; it is not affiliated with or endorsed by Nous Research.

Licensed under MIT — see [LICENSE](LICENSE) and [NOTICE](NOTICE). The original copyright notice (© Nous Research) is retained as required by the MIT license.

The Nous **Hermes** LLM models are a separate product and keep their original names throughout this codebase (model selection still works).
