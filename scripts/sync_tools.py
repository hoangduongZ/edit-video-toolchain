#!/usr/bin/env python3
"""Manage upstream video-editing tools cloned inside edit-video-toolchain/tools/."""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "tools.json"


def load_manifest() -> tuple[Path, list[dict]]:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    return ROOT / data["tools_dir"], data["tools"]


def cmd_status() -> None:
    tools_dir, tools = load_manifest()
    print(f"Toolchain directory: {tools_dir}\n")
    for t in tools:
        p = tools_dir / t["name"]
        state = "OK" if p.exists() else "MISSING"
        git_tag = " (git)" if (p / ".git").exists() else ""
        print(f"  [{state:7}] {t['name']:20}{git_tag} — {t['role']}")


def cmd_bootstrap() -> None:
    tools_dir, tools = load_manifest()
    tools_dir.mkdir(parents=True, exist_ok=True)
    for t in tools:
        p = tools_dir / t["name"]
        if p.exists():
            print(f"  [SKIP] {t['name']} already exists at {p}")
            continue
        print(f"  [CLONE] {t['name']} <- {t['repo']}")
        subprocess.run(["git", "clone", "--depth", "1", t["repo"], str(p)], check=True)


def cmd_update() -> None:
    tools_dir, tools = load_manifest()
    for t in tools:
        p = tools_dir / t["name"]
        if (p / ".git").exists():
            print(f"  [PULL] {t['name']}")
            subprocess.run(["git", "-C", str(p), "pull", "--ff-only"], check=False)
        else:
            print(f"  [SKIP] {t['name']} (not a git checkout)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Sync upstream tools in edit-video-toolchain.")
    parser.add_argument("action", choices=["status", "bootstrap", "update"], help="Action to run")
    args = parser.parse_args()
    if args.action == "status":
        cmd_status()
    elif args.action == "bootstrap":
        cmd_bootstrap()
    elif args.action == "update":
        cmd_update()


if __name__ == "__main__":
    main()
