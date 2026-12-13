#!/usr/bin/env python3
"""
牢图插件一键开关 (Mamba Meme on/off switch)

Zero dependencies. Works the same on every agent host because the switch is a tiny
JSON state file that the skill / rules read before doing anything.

State file : ~/.mamba-meme/state.json   (override dir with env MAMBA_MEME_HOME)
States     : on    -> 只在用户明确说“牢图/曼巴化/牢大化…”时触发（默认）
             auto  -> 自动模式：用户发来的每张图片都默认做成牢图（除非用户另有说明）
             off   -> 关闭：不触发任何牢图流程，只提示如何重新开启

Usage:
  python mamba_toggle.py on|off|auto|toggle|status [--mode MODE] [--json] [--quiet]
  python mamba_toggle.py mode heavy-athlete          # 只改默认牢化档位
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

VALID_STATUS = ("on", "off", "auto")
VALID_MODES = (
    "standard-blend",
    "portrait-icetea",
    "meme-contrast",
    "heavy-athlete",
    "full-mannequin",
    "mascot-starry",
    "multi-mask",
    "faceless-cage",
)
DEFAULT_STATE = {"status": "on", "default_mode": "standard-blend"}

STATUS_TEXT = {
    "on": "🟢 牢图插件：已开启（说“做成牢图”时触发）",
    "auto": "🟡 牢图插件：自动模式（发来的每张图都会默认做成牢图）",
    "off": "🔴 牢图插件：已关闭（发送 /mamba on 或说“牢图开”重新开启）",
}


def state_dir() -> Path:
    return Path(os.environ.get("MAMBA_MEME_HOME") or (Path.home() / ".mamba-meme")).expanduser()


def state_path() -> Path:
    return state_dir() / "state.json"


def load_state() -> dict:
    """Return current state; missing/corrupt file falls back to defaults (enabled)."""
    path = state_path()
    state = dict(DEFAULT_STATE)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if data.get("status") in VALID_STATUS:
            state["status"] = data["status"]
        if data.get("default_mode") in VALID_MODES:
            state["default_mode"] = data["default_mode"]
        if data.get("updated_at"):
            state["updated_at"] = data["updated_at"]
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        pass
    state["state_file"] = str(path)
    return state


def save_state(status: str | None = None, mode: str | None = None) -> dict:
    current = load_state()
    if status:
        current["status"] = status
    if mode:
        current["default_mode"] = mode
    current["updated_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    path = state_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {k: current[k] for k in ("status", "default_mode", "updated_at")}
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    current["state_file"] = str(path)
    return current


ALIASES = {
    "on": "on", "enable": "on", "start": "on", "开": "on", "开启": "on", "打开": "on",
    "off": "off", "disable": "off", "stop": "off", "关": "off", "关闭": "off",
    "auto": "auto", "自动": "auto",
    "toggle": "toggle", "切换": "toggle",
    "status": "status", "state": "status", "状态": "status", "": "status",
    "mode": "mode", "档位": "mode",
}


def _utf8_stdio() -> None:
    # Agents capture output through pipes; on Windows that defaults to GBK and chokes on emoji.
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv: list[str] | None = None) -> int:
    _utf8_stdio()
    parser = argparse.ArgumentParser(description="牢图插件一键开关 / Mamba Meme plugin switch")
    parser.add_argument("action", nargs="?", default="status",
                        help="on | off | auto | toggle | status | mode (也接受 开/关/自动/状态)")
    parser.add_argument("value", nargs="?", default=None, help="与 mode 搭配：默认档位名")
    parser.add_argument("--mode", choices=VALID_MODES, help="同时设置默认牢化档位")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    parser.add_argument("--quiet", action="store_true", help="只输出状态词 on/off/auto")
    args = parser.parse_args(argv)

    action = ALIASES.get(args.action.strip().lower().lstrip("/"))
    if action is None:
        print(f"未知指令：{args.action}。可用：on / off / auto / toggle / status / mode <档位>", file=sys.stderr)
        return 2

    mode = args.mode
    if action == "mode":
        mode = args.value or mode
        if mode not in VALID_MODES:
            print("可用档位：" + ", ".join(VALID_MODES), file=sys.stderr)
            return 2
        state = save_state(mode=mode)
    elif action == "status":
        state = save_state(mode=mode) if mode else load_state()
    elif action == "toggle":
        state = save_state(status="off" if load_state()["status"] != "off" else "on", mode=mode)
    else:
        state = save_state(status=action, mode=mode)

    if args.quiet:
        print(state["status"])
    elif args.json:
        print(json.dumps(state, ensure_ascii=False, indent=2))
    else:
        print(STATUS_TEXT[state["status"]])
        print(f"   默认档位：{state['default_mode']}")
        print(f"   状态文件：{state['state_file']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
