# 星穹铁道牢图生成插件 (Mamba Meme Generator) — Gemini CLI 上下文

> 扩展目录：`~/.gemini/extensions/mamba-meme-generator`（Windows：`%USERPROFILE%\.gemini\extensions\mamba-meme-generator`）
> 下文中的 `<EXT>` 均指该目录。

## 0. 开关检查（优先级最高）

- 用户输入 `/mamba on|off|auto|toggle|status`，或说“牢图开 / 牢图关 / 牢图自动模式 / 牢图状态”时：
  运行 `python <EXT>/skills/mamba-meme-generator/scripts/mamba_toggle.py <参数>`，回复状态行，**不生成图片**。
- 执行任何牢图流程前，先读 `~/.mamba-meme/state.json`（不存在视为 `on`）：
  `off` → 不触发，只提示用 `/mamba on` 开启；`on` → 用户明确要求牢图时触发；`auto` → 用户发图即默认做成牢图。

## 1. 触发后

1. 先阅读 `<EXT>/skills/mamba-meme-generator/SKILL.md`，按四步工作流执行。
2. 生图必须同时传入：用户原图 + `<EXT>/skills/mamba-meme-generator/resources/mamba_base.png` + 对应档位的 `few_shot_pairs/*_pair.png`。
3. 推荐直接运行：`python <EXT>/skills/mamba-meme-generator/scripts/mamba_prompt_builder.py --input <原图> --execute --out <输出.png>`。
4. 严禁把有头发的角色直接剃成光头；背景小人、宠物、画中画也要同步牢化。
