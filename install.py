#!/usr/bin/env python3
"""
Mamba Meme Generator — Cross-Agent One-Click Installer & Uninstaller
跨平台主流 AI Agent 一键安装 / 卸载 / 开关配置器（零第三方依赖，仅使用 Python 3 标准库）

Supported Agents (`--agent`):
  - antigravity : Google Antigravity (~/.gemini/config/plugins/mamba-meme-plugin)
  - claude      : Claude Code (~/.claude/skills/*, ~/.claude/commands/mamba.md, ~/.claude/agents/mamba-artist.md)
  - cursor      : Cursor (~/.cursor/skills/*, ~/.cursor/commands/mamba.md; or <project>/.cursor/...)
  - codex       : OpenAI Codex (~/.codex/skills/*, ~/.codex/prompts/mamba.md, ~/.agents/skills/*)
  - gemini-cli  : Gemini CLI (~/.gemini/extensions/mamba-meme-generator)
  - windsurf    : Windsurf (~/.codeium/windsurf/skills/*; or <project>/.windsurf/...)
  - cline       : Cline (~/.cline/skills/*; or <project>/.cline/skills/*)
  - roo         : Roo Code (~/.roo/skills/*, ~/.roo/commands/mamba.md)
  - universal   : Universal Agent Skills standard (~/.agents/skills/* — works with WorkBuddy, OpenClaw, Copilot, etc.)
  - auto        : Auto-detect installed agent config folders on this machine (default)
  - all         : Install for all supported global locations

Usage examples:
  python install.py                        # 自动检测本机已有的 Agent 并一键安装
  python install.py --agent claude         # 仅安装到 Claude Code
  python install.py --agent cursor --project /path/to/repo   # 安装到指定项目的 .cursor 目录
  python install.py --uninstall            # 从已安装位置一键卸载
  python install.py --list                 # 查看各 Agent 目标路径与当前安装状态
"""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
PLUGIN_DIR_NAME = "mamba-meme-plugin"
SKILL_NAMES = ("mamba-meme-generator", "mamba-switch")

ALL_AGENTS = (
    "antigravity",
    "claude",
    "cursor",
    "codex",
    "gemini-cli",
    "windsurf",
    "cline",
    "roo",
    "universal",
)


def _utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def _copy_tree(src: Path, dst: Path) -> None:
    if src.resolve() == dst.resolve():
        return
    if dst.exists() or dst.is_symlink():
        if dst.is_dir() and not dst.is_symlink():
            shutil.rmtree(dst)
        else:
            dst.unlink()
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(
        src,
        dst,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".git", ".DS_Store"),
    )


def _remove_path(target: Path) -> bool:
    if not (target.exists() or target.is_symlink()):
        return False
    if target.is_dir() and not target.is_symlink():
        shutil.rmtree(target)
    else:
        target.unlink()
    return True


def _render_template(template_rel: str, skill_dir: Path, args_token: str = "$ARGUMENTS") -> str:
    tpl = (REPO_ROOT / template_rel).read_text(encoding="utf-8")
    posix_skill_dir = skill_dir.resolve().as_posix()
    return tpl.replace("{{SKILL_DIR}}", posix_skill_dir).replace("{{ARGS}}", args_token)


def _install_skills_into(skills_root: Path) -> Path:
    for name in SKILL_NAMES:
        _copy_tree(REPO_ROOT / "skills" / name, skills_root / name)
    return skills_root / "mamba-meme-generator"


def _uninstall_skills_from(skills_root: Path) -> list[Path]:
    removed: list[Path] = []
    for name in SKILL_NAMES:
        p = skills_root / name
        if _remove_path(p):
            removed.append(p)
    return removed


def detect_agents(home: Path) -> list[str]:
    found: list[str] = []
    checks = {
        "antigravity": home / ".gemini" / "config",
        "claude": home / ".claude",
        "cursor": home / ".cursor",
        "codex": home / ".codex",
        "gemini-cli": home / ".gemini" / "extensions",
        "windsurf": home / ".codeium" / "windsurf",
        "cline": home / ".cline",
        "roo": home / ".roo",
        "universal": home / ".agents",
    }
    for agent, marker in checks.items():
        if marker.exists():
            found.append(agent)
    return found or ["universal"]


def install_for_agent(agent: str, home: Path, project: Path | None) -> list[str]:
    installed: list[str] = []

    if agent == "antigravity":
        base = (project / ".agents" / "plugins" / PLUGIN_DIR_NAME) if project else (
            home / ".gemini" / "config" / "plugins" / PLUGIN_DIR_NAME
        )
        _copy_tree(REPO_ROOT, base)
        installed.append(str(base))

    elif agent == "claude":
        root = (project / ".claude") if project else (home / ".claude")
        main_skill = _install_skills_into(root / "skills")
        installed.append(str(root / "skills" / "mamba-meme-generator"))
        installed.append(str(root / "skills" / "mamba-switch"))

        agent_dst = root / "agents" / "mamba-artist.md"
        agent_dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(REPO_ROOT / "agents" / "mamba-artist.md", agent_dst)
        installed.append(str(agent_dst))

        cmd_dst = root / "commands" / "mamba.md"
        cmd_dst.parent.mkdir(parents=True, exist_ok=True)
        cmd_body = (
            "---\n"
            "description: \"牢图插件一键开关：/mamba on | off | auto | toggle | status | mode <档位>\"\n"
            "argument-hint: \"[on|off|auto|toggle|status|mode <档位>]\"\n"
            "---\n\n"
            + _render_template("integrations/command.template.md", main_skill, "$ARGUMENTS")
        )
        cmd_dst.write_text(cmd_body, encoding="utf-8")
        installed.append(str(cmd_dst))

    elif agent == "cursor":
        root = (project / ".cursor") if project else (home / ".cursor")
        main_skill = _install_skills_into(root / "skills")
        installed.append(str(root / "skills" / "mamba-meme-generator"))
        installed.append(str(root / "skills" / "mamba-switch"))

        cmd_dst = root / "commands" / "mamba.md"
        cmd_dst.parent.mkdir(parents=True, exist_ok=True)
        cmd_dst.write_text(
            _render_template("integrations/command.template.md", main_skill, "用户传入的参数"),
            encoding="utf-8",
        )
        installed.append(str(cmd_dst))

        if project:
            rule_dst = root / "rules" / "mamba-meme.mdc"
            rule_dst.parent.mkdir(parents=True, exist_ok=True)
            mdc = (
                "---\n"
                "description: 牢图生成器 (Mamba Meme) 开关与生图路由规则\n"
                "alwaysApply: true\n"
                "---\n\n"
                + _render_template("integrations/rule.template.md", main_skill)
            )
            rule_dst.write_text(mdc, encoding="utf-8")
            installed.append(str(rule_dst))

    elif agent == "codex":
        root = (project / ".agents") if project else (home / ".codex")
        main_skill = _install_skills_into(root / "skills")
        installed.append(str(root / "skills" / "mamba-meme-generator"))
        installed.append(str(root / "skills" / "mamba-switch"))

        if not project:
            # Also mirror into ~/.agents/skills for Codex >= 0.100 universal skill discovery
            _install_skills_into(home / ".agents" / "skills")
            prompt_dst = home / ".codex" / "prompts" / "mamba.md"
            prompt_dst.parent.mkdir(parents=True, exist_ok=True)
            prompt_dst.write_text(
                _render_template("integrations/command.template.md", main_skill, "$ARGUMENTS"),
                encoding="utf-8",
            )
            installed.append(str(prompt_dst))

    elif agent == "gemini-cli":
        dst = home / ".gemini" / "extensions" / "mamba-meme-generator"
        _copy_tree(REPO_ROOT, dst)
        installed.append(str(dst))

    elif agent == "windsurf":
        root = (project / ".windsurf") if project else (home / ".codeium" / "windsurf")
        main_skill = _install_skills_into(root / "skills")
        installed.append(str(root / "skills" / "mamba-meme-generator"))
        installed.append(str(root / "skills" / "mamba-switch"))
        wf_dir = (project / ".windsurf" / "workflows") if project else (root / "global_workflows")
        wf_dir.mkdir(parents=True, exist_ok=True)
        wf_dst = wf_dir / "mamba.md"
        wf_dst.write_text(
            "---\ndescription: 牢图插件一键开关 (on / off / auto / status)\n---\n\n"
            + _render_template("integrations/command.template.md", main_skill, "用户输入的参数"),
            encoding="utf-8",
        )
        installed.append(str(wf_dst))

    elif agent == "cline":
        root = (project / ".cline") if project else (home / ".cline")
        _install_skills_into(root / "skills")
        installed.append(str(root / "skills" / "mamba-meme-generator"))
        installed.append(str(root / "skills" / "mamba-switch"))

    elif agent == "roo":
        root = (project / ".roo") if project else (home / ".roo")
        main_skill = _install_skills_into(root / "skills")
        installed.append(str(root / "skills" / "mamba-meme-generator"))
        installed.append(str(root / "skills" / "mamba-switch"))
        cmd_dst = root / "commands" / "mamba.md"
        cmd_dst.parent.mkdir(parents=True, exist_ok=True)
        cmd_dst.write_text(
            "---\ndescription: \"牢图插件一键开关 (on / off / auto / status)\"\n---\n\n"
            + _render_template("integrations/command.template.md", main_skill, "$ARGUMENTS"),
            encoding="utf-8",
        )
        installed.append(str(cmd_dst))

    elif agent == "universal":
        root = (project / ".agents") if project else (home / ".agents")
        _install_skills_into(root / "skills")
        installed.append(str(root / "skills" / "mamba-meme-generator"))
        installed.append(str(root / "skills" / "mamba-switch"))

    return installed


def uninstall_for_agent(agent: str, home: Path, project: Path | None) -> list[str]:
    removed: list[str] = []

    def rm(p: Path) -> None:
        if _remove_path(p):
            removed.append(str(p))

    if agent == "antigravity":
        rm((project / ".agents" / "plugins" / PLUGIN_DIR_NAME) if project else (
            home / ".gemini" / "config" / "plugins" / PLUGIN_DIR_NAME
        ))
    elif agent == "claude":
        root = (project / ".claude") if project else (home / ".claude")
        removed.extend(str(p) for p in _uninstall_skills_from(root / "skills"))
        rm(root / "agents" / "mamba-artist.md")
        rm(root / "commands" / "mamba.md")
    elif agent == "cursor":
        root = (project / ".cursor") if project else (home / ".cursor")
        removed.extend(str(p) for p in _uninstall_skills_from(root / "skills"))
        rm(root / "commands" / "mamba.md")
        rm(root / "rules" / "mamba-meme.mdc")
    elif agent == "codex":
        root = (project / ".agents") if project else (home / ".codex")
        removed.extend(str(p) for p in _uninstall_skills_from(root / "skills"))
        if not project:
            rm(home / ".codex" / "prompts" / "mamba.md")
    elif agent == "gemini-cli":
        rm(home / ".gemini" / "extensions" / "mamba-meme-generator")
    elif agent == "windsurf":
        root = (project / ".windsurf") if project else (home / ".codeium" / "windsurf")
        removed.extend(str(p) for p in _uninstall_skills_from(root / "skills"))
        rm(((project / ".windsurf" / "workflows") if project else (root / "global_workflows")) / "mamba.md")
    elif agent == "cline":
        root = (project / ".cline") if project else (home / ".cline")
        removed.extend(str(p) for p in _uninstall_skills_from(root / "skills"))
    elif agent == "roo":
        root = (project / ".roo") if project else (home / ".roo")
        removed.extend(str(p) for p in _uninstall_skills_from(root / "skills"))
        rm(root / "commands" / "mamba.md")
    elif agent == "universal":
        root = (project / ".agents") if project else (home / ".agents")
        removed.extend(str(p) for p in _uninstall_skills_from(root / "skills"))
    return removed


def main() -> int:
    _utf8_stdio()
    parser = argparse.ArgumentParser(description="星穹铁道牢图生成插件 (Mamba Meme Plugin) 跨平台一键安装器")
    parser.add_argument(
        "--agent",
        "-a",
        default="auto",
        help="目标 Agent：auto(默认自动识别) | all | " + " | ".join(ALL_AGENTS) + "（可用逗号分隔多个）",
    )
    parser.add_argument("--project", "-p", default=None, help="安装到指定项目目录（留空则全局安装）")
    parser.add_argument("--uninstall", "-u", action="store_true", help="卸载已安装的插件与技能文件")
    parser.add_argument("--list", "-l", action="store_true", help="仅检测并列出本机可安装的 Agent 环境")
    parser.add_argument(
        "--init-state",
        choices=["on", "off", "auto"],
        default="on",
        help="安装后初始化开关状态（若尚无状态文件，默认 on）",
    )
    args = parser.parse_args()

    home = Path(os.environ.get("MAMBA_INSTALL_HOME") or Path.home()).expanduser().resolve()
    project = Path(args.project).expanduser().resolve() if args.project else None

    if args.list:
        detected = set(detect_agents(home))
        print("🔍 本机 Agent 环境检测结果：")
        for a in ALL_AGENTS:
            mark = "✅ 已检测到目录" if a in detected else "⚪ 未检测到默认目录（仍可指定 --agent 安装）"
            print(f"  - {a:<13} : {mark}")
        return 0

    raw_targets = [x.strip().lower() for x in args.agent.split(",") if x.strip()]
    if "all" in raw_targets:
        targets = list(ALL_AGENTS)
    elif "auto" in raw_targets:
        targets = detect_agents(home)
    else:
        unknown = [x for x in raw_targets if x not in ALL_AGENTS]
        if unknown:
            print(f"❌ 未知的 Agent 名称：{', '.join(unknown)}。支持：auto, all, {', '.join(ALL_AGENTS)}", file=sys.stderr)
            return 2
        targets = raw_targets

    if args.uninstall:
        total = 0
        for agent in targets:
            removed = uninstall_for_agent(agent, home, project)
            for item in removed:
                print(f"🗑️  [{agent}] 已移除：{item}")
                total += 1
        print("✅ 卸载完成。" if total else "ℹ️ 未发现需要移除的文件。")
        return 0

    print(f"🚀 正在安装 星穹铁道牢图生成插件 (v1.1.0) -> {', '.join(targets)}")
    for agent in targets:
        paths = install_for_agent(agent, home, project)
        for item in paths:
            print(f"  ✅ [{agent}] -> {item}")

    # Initialize switch state if not present yet
    toggle_script = REPO_ROOT / "skills" / "mamba-meme-generator" / "scripts" / "mamba_toggle.py"
    sys.path.insert(0, str(toggle_script.parent))
    import mamba_toggle  # noqa: E402

    if not mamba_toggle.state_path().exists():
        state = mamba_toggle.save_state(status=args.init_state)
    else:
        state = mamba_toggle.load_state()

    print("\n" + mamba_toggle.STATUS_TEXT[state["status"]])
    print(f"   默认档位：{state['default_mode']}")
    print("   一键开关：在聊天中输入 `/mamba off`（关闭）、`/mamba on`（开启）、`/mamba auto`（发图自动牢化）、`/mamba status`（查看状态）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
