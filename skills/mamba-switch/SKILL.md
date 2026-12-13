---
name: mamba-switch
description: >-
  One-click on/off switch for the Mamba Meme (牢图) plugin. Use this skill whenever the user
  wants to turn the 牢图 plugin on, off, into auto mode, change its default style, or check its
  status — e.g. "/mamba on", "/mamba off", "/mamba auto", "/mamba status", "/mamba mode heavy-athlete",
  "牢图开", "牢图关", "关闭牢图插件", "开启牢图", "牢图自动模式", "牢图状态".
---

# 牢图插件一键开关 (mamba-switch)

开关状态保存在 `~/.mamba-meme/state.json`（Windows 为 `%USERPROFILE%\.mamba-meme\state.json`），
所有平台、所有会话共用同一份状态，**切换后立即生效，无需重启 Agent**。

## 指令对照

| 用户说 | 执行 | 效果 |
| :--- | :--- | :--- |
| `/mamba on`、`牢图开`、`开启牢图` | `on` | 开启：用户明确说“做成牢图/曼巴化/牢大化”时触发 |
| `/mamba auto`、`牢图自动模式` | `auto` | 自动：用户发来的每张图片都默认做成牢图（用户另有要求时以用户为准） |
| `/mamba off`、`牢图关`、`关闭牢图插件` | `off` | 关闭：完全不触发牢图流程 |
| `/mamba` 、`/mamba toggle`、`牢图切换` | `toggle` | 开 ⇄ 关 来回切换 |
| `/mamba status`、`牢图状态` | `status` | 查看当前状态与默认档位 |
| `/mamba mode <档位>` | `mode <档位>` | 修改默认牢化档位（见下表） |

可用档位：`standard-blend`（默认，标准精修）、`portrait-icetea`、`meme-contrast`（白身黑脸反差）、
`heavy-athlete`（24号球衣+冰红茶+篮球）、`full-mannequin`、`mascot-starry`、`multi-mask`、`faceless-cage`。

## 执行步骤

1. 运行开关脚本（脚本位于同插件的 `mamba-meme-generator` 技能内，即本文件所在目录的兄弟目录）：

   ```bash
   python "<插件根目录>/skills/mamba-meme-generator/scripts/mamba_toggle.py" <on|off|auto|toggle|status|mode> [档位]
   ```

   macOS / Linux 若没有 `python` 命令则用 `python3`。

2. **没有 Python 时的兜底**：直接写入状态文件（目录不存在则先创建），内容示例：

   ```json
   { "status": "off", "default_mode": "standard-blend" }
   ```

3. 把脚本输出的那一行状态（🟢 / 🟡 / 🔴）原样告诉用户即可，不要额外生成任何图片。
