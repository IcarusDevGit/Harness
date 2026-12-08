"""Bind Antigravity's global MCP config to the current Harness project."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

DEFAULT_SERVER_NAME = "atlas-live-lens"


def resolve_default_mcp_config_path() -> Path:
    """Return the default Antigravity global MCP configuration path."""
    return Path.home() / ".gemini" / "config" / "mcp_config.json"


def bind_atlas_mcp_server(
    project_root: Path,
    mcp_config_path: Path,
    *,
    server_name: str = DEFAULT_SERVER_NAME,
) -> Path:
    """Update ``mcp_config.json`` so ``atlas-live-lens`` points at ``project_root``.

    Args:
        project_root: Repository root containing ``.harness/rag.yaml``.
        mcp_config_path: Path to the global ``mcp_config.json`` file.
        server_name: Key under ``mcpServers`` to create or update.

    Returns:
        Resolved path to the updated ``mcp_config.json`` file.

    Raises:
        FileNotFoundError: If ``<project_root>/.harness/rag.yaml`` is missing.
        ValueError: If an existing ``mcp_config.json`` contains invalid JSON or structure.
    """
    # Validate that the target directory is an initialized Harness project
    resolved_project_root = project_root.resolve()
    manifest_path = resolved_project_root / ".harness" / "rag.yaml"
    if not manifest_path.is_file():
        raise FileNotFoundError(
            f"Missing {manifest_path}. Run `atlas project init` from the project root first."
        )

    # Load existing MCP configuration while preserving unrelated servers
    config_payload: dict[str, Any]
    if mcp_config_path.exists():
        raw_content = mcp_config_path.read_text(encoding="utf-8").strip()
        if raw_content:
            parsed = json.loads(raw_content)
            if not isinstance(parsed, dict):
                raise ValueError(f"Expected JSON object in {mcp_config_path}.")
            config_payload = parsed
        else:
            config_payload = {}
    else:
        config_payload = {}

    # Upsert the atlas-live-lens entry for the resolved project root
    mcp_servers = config_payload.setdefault("mcpServers", {})
    if not isinstance(mcp_servers, dict):
        raise ValueError(f"Expected 'mcpServers' to be a JSON object in {mcp_config_path}.")

    mcp_servers[server_name] = {
        "command": "atlas",
        "args": ["mcp", "--project", str(resolved_project_root)],
    }

    # Write updated configuration atomically so partial writes never corrupt existing servers
    mcp_config_path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = mcp_config_path.with_suffix(".json.tmp")
    temp_path.write_text(json.dumps(config_payload, indent=2) + "\n", encoding="utf-8")
    temp_path.replace(mcp_config_path)

    return mcp_config_path


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments for binding the global Antigravity MCP server."""
    parser = argparse.ArgumentParser(
        description="Point Antigravity's global mcp_config.json at the current Harness project."
    )
    parser.add_argument(
        "--project",
        type=Path,
        default=Path.cwd(),
        help="Target Harness project root (defaults to current working directory).",
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=resolve_default_mcp_config_path(),
        help="Path to mcp_config.json (defaults to ~/.gemini/config/mcp_config.json).",
    )
    parser.add_argument(
        "--server-name",
        default=DEFAULT_SERVER_NAME,
        help=f"MCP server key name (defaults to '{DEFAULT_SERVER_NAME}').",
    )
    return parser.parse_args()


def main() -> int:
    """CLI entrypoint for binding Antigravity's global MCP config."""
    args = parse_args()
    updated_path = bind_atlas_mcp_server(
        args.project,
        args.config,
        server_name=args.server_name,
    )
    print(f"Bound '{args.server_name}' in {updated_path} -> {args.project.resolve()}")
    print("Reload MCP servers in your IDE if it is already running.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
