# 星穹铁道牢图生成插件 (Mamba Meme Generator)

> 技能目录：`{{SKILL_DIR}}`
> 开关脚本：`{{SKILL_DIR}}/scripts/mamba_toggle.py`

## 0. 开关检查（优先级最高）

- 用户说 `/mamba on|off|auto|toggle|status|mode <档位>`、“牢图开 / 牢图关 / 牢图自动模式 / 牢图状态”时：
  运行 `python "{{SKILL_DIR}}/scripts/mamba_toggle.py" <参数>`，把输出的状态行回复给用户，**不生成图片**。
- 执行任何牢图流程前，先读 `~/.mamba-meme/state.json`（文件不存在视为 `on`）：
  - `off` → 不执行牢图流程，只提示“牢图插件已关闭，发送 `/mamba on` 即可开启”。
  - `on` → 用户明确要求“牢图 / 牢化 / 曼巴化 / 牢大化 / 科比化”时才触发。
  - `auto` → 用户发图且没有其他明确需求时，默认直接做成牢图。
  - 用户没指定风格时，使用 `default_mode` 字段的档位。

## 1. 触发后

1. 先完整阅读 `{{SKILL_DIR}}/SKILL.md`，严格按其中的四步工作流执行（看图诊断 → 选档位 → 挂参考图生图 → 质检）。
2. 生图时必须同时传入：用户原图 + `{{SKILL_DIR}}/resources/mamba_base.png` + 对应档位的 `resources/few_shot_pairs/*_pair.png`。
3. 宿主没有内置生图工具时，运行 `python "{{SKILL_DIR}}/scripts/mamba_prompt_builder.py" --input <原图> --execute --out <输出路径>`
   （需要 `gemini-api` CLI、`GEMINI_API_KEY` 或 `OPENAI_API_KEY` 之一）。
4. 严禁把有头发的角色直接剃成光头；背景小人、宠物、画中画也要同步牢化。
