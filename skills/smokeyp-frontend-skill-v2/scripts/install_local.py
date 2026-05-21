#!/usr/bin/env python3
"""Install this plugin into the local SmokeyP marketplace."""

import json
import shutil
from pathlib import Path


PLUGIN_ROOT = Path(__file__).resolve().parent.parent
PLUGIN_NAME = "smokeyp-frontend-skill-v2"
VERSION = "0.1.0"
MARKET_NAME = "smokeyp-local-market"
HOME = Path.home()
MARKETPLACE = HOME / ".agents" / "plugins" / "marketplace.json"
MARKET_PLUGIN_DIR = HOME / ".agents" / "plugins" / "plugins"
CACHE_VERSION_DIR = HOME / ".codex" / "plugins" / "cache" / MARKET_NAME / PLUGIN_NAME / VERSION
CONFIG = HOME / ".codex" / "config.toml"


def load_marketplace():
    if MARKETPLACE.exists():
        return json.loads(MARKETPLACE.read_text(encoding="utf-8"))
    return {
        "name": MARKET_NAME,
        "interface": {"displayName": "SmokeyP Local Market"},
        "plugins": [],
    }


def write_marketplace_entry():
    MARKETPLACE.parent.mkdir(parents=True, exist_ok=True)
    data = load_marketplace()
    data.setdefault("name", MARKET_NAME)
    data.setdefault("interface", {"displayName": "SmokeyP Local Market"})
    plugins = data.setdefault("plugins", [])
    entry = {
        "name": PLUGIN_NAME,
        "source": {"source": "local", "path": f"./plugins/{PLUGIN_NAME}"},
        "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
        "category": "Design",
    }
    existing_index = next(
        (index for index, item in enumerate(plugins) if item.get("name") == PLUGIN_NAME),
        None,
    )
    if existing_index is None:
        plugins.append(entry)
    else:
        plugins[existing_index] = entry
    MARKETPLACE.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def write_live_link():
    MARKET_PLUGIN_DIR.mkdir(parents=True, exist_ok=True)
    link = MARKET_PLUGIN_DIR / PLUGIN_NAME
    if link.is_symlink() or link.exists():
        if link.resolve(strict=False) == PLUGIN_ROOT:
            return
        if link.is_dir() and not link.is_symlink():
            raise SystemExit(f"Refusing to replace directory: {link}")
        link.unlink()
    link.symlink_to(PLUGIN_ROOT, target_is_directory=True)


def write_cache_copy():
    if CACHE_VERSION_DIR.exists() or CACHE_VERSION_DIR.is_symlink():
        shutil.rmtree(CACHE_VERSION_DIR)
    CACHE_VERSION_DIR.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(
        PLUGIN_ROOT,
        CACHE_VERSION_DIR,
        ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc", ".plugin-eval"),
    )


def write_config_entry():
    CONFIG.parent.mkdir(parents=True, exist_ok=True)
    text = CONFIG.read_text(encoding="utf-8") if CONFIG.exists() else ""
    header = f'[plugins."{PLUGIN_NAME}@{MARKET_NAME}"]'
    if header in text:
        lines = text.splitlines()
        index = lines.index(header)
        if index + 1 < len(lines) and lines[index + 1].startswith("enabled ="):
            lines[index + 1] = "enabled = true"
        else:
            lines.insert(index + 1, "enabled = true")
        CONFIG.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
        return
    separator = "\n\n" if text.strip() else ""
    CONFIG.write_text(text.rstrip() + separator + f'{header}\nenabled = true\n', encoding="utf-8")


def main():
    write_marketplace_entry()
    write_live_link()
    write_cache_copy()
    write_config_entry()
    print(f"Installed {PLUGIN_NAME} into {MARKET_NAME}")
    print(f"Marketplace: {MARKETPLACE}")
    print(f"Live source: {MARKET_PLUGIN_DIR / PLUGIN_NAME}")
    print(f"Cache copy: {CACHE_VERSION_DIR}")


if __name__ == "__main__":
    main()
