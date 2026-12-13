---
description: 牢图插件一键开关：/mamba on | off | auto | toggle | status | mode <档位>
argument-hint: "[on|off|auto|toggle|status|mode <档位>]"
allowed-tools: Bash(python:*), Bash(python3:*)
---

执行牢图插件开关，参数：`$ARGUMENTS`（为空时视为 `status`）。

1. 运行：

   ```bash
   python "${CLAUDE_PLUGIN_ROOT}/skills/mamba-meme-generator/scripts/mamba_toggle.py" $ARGUMENTS
   ```

   - 若 `CLAUDE_PLUGIN_ROOT` 为空（以独立技能方式安装），改用
     `~/.claude/skills/mamba-meme-generator/scripts/mamba_toggle.py`。
   - 没有 `python` 时改用 `python3`；都没有时，直接把 `{"status": "<on|off|auto>", "default_mode": "standard-blend"}`
     写入 `~/.mamba-meme/state.json`。

2. 把脚本输出的状态行原样回复给用户，不要生成图片。
