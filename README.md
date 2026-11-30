<p align="center">
  <h1 align="center">⚡ AgentFleet</h1>
  <p align="center"><strong>The Open Source Multi-CLI Agent Fleet Orchestrator & Context Governance Framework</strong></p>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT"></a>
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/Python-3.10%2B-brightgreen.svg" alt="Python 3.10+"></a>
  <a href="fleet_config.json"><img src="https://img.shields.io/badge/Fleet-5%20Sequential%20Worker%20Lanes-purple.svg" alt="5 Sequential Worker Lanes"></a>
  <a href="HOOKS_GUIDE.md"><img src="https://img.shields.io/badge/Hooks-33%20Automated%20Triggers-cyan.svg" alt="33 Hooks"></a>
  <a href="AGENTS.md"><img src="https://img.shields.io/badge/Brain%20Boot-3%20Files%20%2F%2025%20KB-gold.svg" alt="Brain 3 Files / 25 KB"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-Welcome-emerald.svg" alt="PRs Welcome"></a>
</p>

<p align="center">
  <strong>[English] | <a href="README.ar.md">🌐 اقرأ باللغة العربية (README.ar.md)</a> | <a href="USER_GUIDE.md">📘 User Guide</a></strong>
</p>

---

## 📖 Overview

**AgentFleet** (developed inside the *Claude & Antigravity Ecosystem*) is an open-source orchestration framework that federates frontier AI coding CLI harnesses (**Claude Code CLI**, **Antigravity CLI / Gemini**, **OpenCode CLI**, and **Codex CLI**) into a cooperative, autonomous engineering team.

Rather than relying on a single agent that hallucinates, suffers context rot, or explodes token costs, AgentFleet implements **Separation of Concerns**, **Progressive Disclosure**, and **Adversarial Quality Gates** to deliver production-grade software with zero token waste.

```mermaid
flowchart TD
    User["Developer Brief / Task"] --> Master["Master Orchestrator\n(Claude Code CLI / Opus Max & Antigravity IDE)"]

    subgraph Fleet ["Distributed Multi-CLI Execution Fleet"]
        direction TB
        Master -->|M1: Parallel Survey| Survey["Parallel Explorers\n(agcli • OpenCode GLM • Spark)"]
        Master -->|M2: Phased Implementation| Build["Batch Workers (Max 4 Files/Batch)\n(OpenCode GLM • Cline CLI • agcli)"]
        Master -->|M3: Adversarial Review| Review["Reviewers & Stress Testing\n(DeepSeek V4 • agcli Browser QA)"]
    end

    Review --> Gate{"Milestone Gate Verification"}
    Gate -->|Pass| ClaudeSignOff["M4: Forensic Audit & Sole Testing Authority\n(Claude Code CLI exclusively runs tests & grants [APPROVED])"]
    Gate -->|Fail / Regressions| Build
    ClaudeSignOff --> Verified["Production Release & Git Sync"]
```

---

## 🚀 Key Architectural Pillars

### 1. Collaborative Multi-CLI Division of Labor & Five Sequential Worker Lanes
Different models possess distinct superpowers and cost structures. AgentFleet orchestrates them cooperatively across **five sequential worker lanes** (`worker_1`–`worker_5` in [fleet_config.json](fleet_config.json)):
* **Claude Code CLI (`Opus 5.5 Max / Sonnet 5.5`)**: High-level architectural planning, Devil's Advocate audits, and the **Testing Gate / Exclusive Testing Monopoly** (`[C-21]`). Only Claude Code runs automated test suites and grants final `[APPROVED]` sign-off (handoffs during failover are tagged `[PROVISIONAL]`).
* **Antigravity CLI (`agcli` - Gemini 3.8 Flash High)**: Headless terminal executor for responsive UI architectures, Jetpack Compose, Web views, and DOM manipulation, executing **five sequential worker lanes** one process at a time on Windows (`[C-78]`) with deterministic failover.
* **OpenCode CLI (`GLM 5.3 Flash` & `Meta Muse Spark 1.3`)**: Fast, high-throughput terminal executor for shell commands, database migrations, DAOs, repositories, and backend endpoints (`[C-31]`), restricted to static checks only.
* **Codex CLI (`GPT-6.2 Soul`)**: Complex mathematical parsers, deep algorithmic refactoring, and static/configuration review.
* **Antigravity IDE**: Visual interactive developer workbench and cockpit for real-time human-in-the-loop inspection.

### 2. Brain Boot Budget & Context Window Governance (3 Files / 25 KB & 30k–300k Sweet Spot)
Standard coding assistants degrade rapidly as conversational context expands. AgentFleet enforces two complementary controls:
* **Brain Boot Ceiling (`[C-107]`):** Session boot opens at most **3 files and 25 KB** cumulative size (the root constitution, active state/home index, and one relevant master note). Arabic and multilingual notes exceeding **300 lines** are split into modular files rather than judged on raw UTF-8 byte size.
* 🟢 **Green Zone (< 180k tokens)**: 100% attention fidelity. Standard progressive disclosure (`mode=signatures`).
* 🟡 **Yellow Zone (180k – 240k tokens)**: Full file reads banned; slice inspections restricted to $\le 50$ lines.
* 🟠 **Orange Zone (240k – 300k tokens)**: Finalize micro-task, commit clean Git state, snapshot lessons.
* 🔴 **Red Zone (> 300k tokens)**: Attention degradation barrier. Enforces Hook 25 (`/strategic-clear`) and generates structured resumption prompts.

### 3. Continuous Automation via 33 System Hooks
AgentFleet registers **33 automated triggers** in [HOOKS_GUIDE.md](HOOKS_GUIDE.md) (synced to [HOOKS_GUIDE.xlsx](HOOKS_GUIDE.xlsx)):
* **Hook 01**: Session Start & RTL / Linguistic Guard.
* **Hook 03**: Smart Agent Tailoring & Dynamic Pruning (`project_agent_tailor.py`).
* **Hook 19**: Post-Edit Quality & Clean Code Guard.
* **Hook 20**: Global Resource Scouting, Modern Web & Chrome Extensions, Document Extraction, Supported GPU Capability Inspection & Defensive Review.
* **Hook 22**: Multi-CLI Fleet Session Mode & Autonomous Delegation.
* **Hook 26**: Prompt Library Curator & Excel Automation.
* **Hook 27**: Context Window Telemetry Advisor.
* **Hook 31**: Multi-CLI Fleet Teamwork Orchestrator (`tools/fleet_teamwork_orchestrator.py`).
* **Hook 32**: Loka Context Orchestrator & Minimal Blast Radius Build OS.
* **Hook 33**: Weekly Rules Evolution Protocol & Five-Gate Rubric Audit (`PROMPT_FLEET_REFACTORING.md`).

### 4. Testing Gate & Hybrid Web QA Evidence (`[C-21]`, `[C-96]`)
Workers run static syntax, schema, and privacy checks only and submit reproducible execution evidence (including zero-cost local browser QA via `webapp-qa-tester` under `[C-96]`). **Claude Code CLI** owns the **Testing Gate** (`[C-21]`): it runs automated test suites exclusively and records the final `[APPROVED]` verdict before merge or release.

---

## ⚡ 60-Second Quickstart

### Prerequisites
* Python 3.10 or higher.
* Git.

### 1. Editable Installation
Clone the repository and install `agentfleet` in **editable mode** (`pip install -e .`) from the repository root:
```bash
git clone https://github.com/ibrahimalkateb965-tech/Claude-Antigravity-Workspace.git
cd Claude-Antigravity-Workspace
pip install -e .
```

### 2. Verify Fleet Status & Registered 33 Hooks
```bash
agentfleet status
agentfleet hooks
```

### 3. Initialize a Teamwork Task (Hook 31)
```bash
# Initialize a distributed fleet milestone preview
agentfleet teamwork init --name "Feature_X" --objective "Implement offline sync caching"

# Inspect active milestone gates
agentfleet teamwork status
```

### 4. Launch Interactive Web Explorers
AgentFleet bundles built-in interactive HTML5 web applications ([Hooks Library](03_Dynamic_Hooks_Library/index.html) and [Prompt Library](03_Dynamic_Prompt_Library/index.html)):
```bash
# Launch Dynamic Hooks Library visualizer
agentfleet hooks --open

# Open prompt library curator
agentfleet curate --help
```

---

## 📁 Repository Structure

```
Claude-Antigravity-Workspace/
├── pyproject.toml              # Modern Python packaging configuration (editable install)
├── LICENSE                     # Official MIT License
├── README.md                   # Primary English documentation
├── README.ar.md                # Comprehensive Arabic guide & architecture
├── USER_GUIDE.md               # Step-by-step usage & setup guide
├── AGENTS.md                   # Shared agent constitution & operating rules
├── fleet_config.json           # Multi-model tiering & 5 sequential worker lanes config
├── HOOKS_GUIDE.md              # Canonical specification for all 33 hooks
├── HOOKS_GUIDE.xlsx            # Generated Excel workbook for all 33 hooks
├── ACTIVE_CONTEXT_INJECTION.md # Mandatory technical invariants & constraints
├── tools/                      # Core automation and orchestration tools
│   ├── cli.py                  # Unified 'agentfleet' CLI entrypoint (status, hooks, teamwork)
│   ├── fleet_teamwork_orchestrator.py # Hook 31 multi-CLI teamwork engine
│   ├── prompt_library_curator.py      # Hook 26 prompt knowledge base
│   └── ag_context_monitor.py          # Hook 27 context telemetry monitor
├── .agents/                    # Specialized agent cards, skills, and templates
│   ├── Sub_Agent/              # Specialist sub-agent role definitions
│   ├── skills/                 # Modular portable skills (MCP, A11y, Compose, Web, Security)
│   └── fleet_teamwork/         # Ephemeral metadata ledgers for active milestones
├── 03_Dynamic_Hooks_Library/   # Interactive browser-based 33-hooks explorer
├── 03_Dynamic_Prompt_Library/  # Interactive prompt library explorer
└── .github/workflows/          # GitHub Actions CI/CD pipelines
```

---

## 🤝 Contributing

We welcome contributions from the global open-source community!
Please review [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on submitting new agent skills, CLI adapters, or hook specifications.

---

## 🛡️ Security

For reporting security vulnerabilities or privacy inquiries, please refer to our [SECURITY.md](SECURITY.md).

---

## 📄 License

This project is open-source software licensed under the [MIT License](LICENSE).
Copyright (c) 2026 Ibrahim Ahmed Ibrahim Alkateb.
