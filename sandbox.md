Start a fresh experiment: Open C:\Dev\PomodoroSandbox in a new window/chat and kick off /openspec-explore for start <task> and stop logging.
Reset back to a clean slate: git reset --hard v0-baseline; git clean -fd
Pull future Harness updates into the sandbox: git pull harness main

Work Session / Pomodoro Logger
Start with: start <task> and stop writing timestamps to a local JSON/CSV file.
Easy follow-up cycles: status, daily summary report, pause/resume, tags.
Why it works: Tiny state machine (idle → running → stopped) that makes /scaffold phase diagrams and /review edge cases (starting twice, stopping when idle) really clear.

## Project-Specific

### Tech Stack & Commands

- **Language / Runtime:** Python 3.12+
- **Tooling / Key Libraries:** `pytest` (testing), standard library (`json`, `datetime`, `pathlib`, `argparse`) — zero runtime dependencies
- **Install:** `uv sync` *(or `pip install -e ".[dev]"` if using standard `venv`)*
- **Build / Typecheck:** `uv run mypy src tests` *(optional — can skip to keep it even simpler)*
- **Test:** `uv run pytest`
- **Lint / Format:** `uv run ruff check .`

### Language-Specific Naming & Style

- **Files & Directories:** `snake_case.py`
- **Types / Classes:** `PascalCase`
- **Functions & Variables:** `snake_case`
- **Constants:** `UPPER_SNAKE_CASE`
- **Test File Convention:** `tests/test_<module>.py`

### Domain Glossary

| Term | Definition |
| :--- | :--- |
| `WorkSession` | A single tracked work interval with a `task_name`, `started_at` (UTC ISO-8601), and optional `ended_at`. |
| `SessionState` | Current tracker state: `idle` (no active session) or `running` (one active session). |
| `SessionLog` | The persisted collection of completed and active `WorkSession` records stored on disk. |

### Architecture & Module Boundaries

- **Source Root:** `src/pomodoro/`
- **Test Root:** `tests/`
- **Boundary Rules:**
  - `src/pomodoro/models.py` (domain types & validation) must not import from `storage.py` or `cli.py`.
  - `src/pomodoro/service.py` (session logic & state transitions) depends on a storage abstraction/interface, never directly on `cli.py`.
  - `src/pomodoro/cli.py` (argument parsing & terminal output) is a thin shell calling `service.py`.

### Project Overrides

- None.

