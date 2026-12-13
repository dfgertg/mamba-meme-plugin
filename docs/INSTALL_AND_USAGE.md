# 星穹铁道牢图生成插件 — 完整安装、开关控制与生图后端配置手册

本文档提供各大主流 AI Agent 的详细路径对照、三种生图后端（原生工具 / Gemini / OpenAI 兼容 API）配置方法，以及常见翻车问题排查。

---

## 一、 主流 AI Agent 安装路径总表

使用 `python install.py --agent <名称>` 会自动按以下标准路径部署（加 `--project <项目路径>` 则安装到项目局部目录）：

| Agent 名称 | `--agent` 参数 | 全局安装目标路径 | 原生 `/mamba` 命令位置 |
| :--- | :--- | :--- | :--- |
| **Google Antigravity** | `antigravity` | `~/.gemini/config/plugins/mamba-meme-plugin/` | 内置 `mamba-switch` 技能 + `rules/AGENTS.md` |
| **Claude Code** | `claude` | `~/.claude/skills/{mamba-meme-generator,mamba-switch}/` | `~/.claude/commands/mamba.md` + `agents/mamba-artist.md` |
| **Cursor** | `cursor` | `~/.cursor/skills/{mamba-meme-generator,mamba-switch}/` | `~/.cursor/commands/mamba.md`（项目级含 `.cursor/rules/mamba-meme.mdc`） |
| **OpenAI Codex** | `codex` | `~/.codex/skills/` 与 `~/.agents/skills/` | `~/.codex/prompts/mamba.md` |
| **Gemini CLI** | `gemini-cli` | `~/.gemini/extensions/mamba-meme-generator/` | `commands/mamba.toml` + `GEMINI.md` |
| **Windsurf** | `windsurf` | `~/.codeium/windsurf/skills/` | `~/.codeium/windsurf/global_workflows/mamba.md` |
| **Cline** | `cline` | `~/.cline/skills/` | 对话口令自动识别（如“牢图关 / 牢图开”） |
| **Roo Code** | `roo` | `~/.roo/skills/` | `~/.roo/commands/mamba.md` |
| **通用开放标准** | `universal` | `~/.agents/skills/` | 适配 WorkBuddy、OpenClaw、Copilot 等 |

> **Windows 路径提示**：上述 `~` 在 Windows 下对应 `%USERPROFILE%`（即 `C:\Users\<你的用户名>`）。

---

## 二、 一键开关机制与命令行快捷控制

开关状态统一记录在：
- **macOS / Linux**：`~/.mamba-meme/state.json`
- **Windows**：`%USERPROFILE%\.mamba-meme\state.json`
- 可通过环境变量 `MAMBA_MEME_HOME` 自定义状态目录。

### 状态文件内容示例
```json
{
  "status": "on",
  "default_mode": "standard-blend",
  "updated_at": "2026-12-12T00:00:00+00:00"
}
```

### 终端快捷控制（无需启动 Agent 对话）

在仓库根目录直接运行：

- **Windows (CMD / PowerShell)**：
  ```powershell
  .\mamba.bat status                 # 查看当前状态
  .\mamba.bat off                    # 一键关闭
  .\mamba.bat on                     # 一键开启
  .\mamba.bat auto                   # 开启发图自动牢化模式
  .\mamba.bat mode heavy-athlete     # 把默认档位改为重度24号球衣档
  ```
- **macOS / Linux**：
  ```bash
  chmod +x ./mamba.sh
  ./mamba.sh off
  ./mamba.sh on --mode standard-blend
  ```

---

## 三、 三种生图后端配置教程

### 后端 1：宿主 Agent 内置生图工具（零配置）
在 **Google Antigravity** 等内置图像生成工具（如 `image-generator`）的环境中，Agent 会自动调用 `mamba_prompt_builder.py` 生成结构化提示词与参考图路径清单，再传入内置生图工具完成绘制，**无需额外配置 API Key**。

### 后端 2：Google Gemini API（`gemini-api` CLI 或 REST API）

1. **方式 A：安装 `gemini-api` CLI**（官方命令行工具），配置 Key 后直接可用：
   ```bash
   gemini-api configure --api-key "你的_GEMINI_API_KEY"
   ```
2. **方式 B：环境变量直连 REST API**：
   - **macOS / Linux (`~/.zshrc` 或 `~/.bashrc`)**：
     ```bash
     export GEMINI_API_KEY="你的_GEMINI_API_KEY"
     # 可选：自定义代理地址或模型
     # export GEMINI_BASE_URL="https://generativelanguage.googleapis.com/v1beta"
     # export MAMBA_GEMINI_MODEL="gemini-3-pro-image"
     ```
   - **Windows (PowerShell)**：
     ```powershell
     $env:GEMINI_API_KEY = "你的_GEMINI_API_KEY"
     ```

### 后端 3：OpenAI 及兼容中转接口 (`/v1/images/edits`)

适用于 `gpt-image-1` 或支持多参考图编辑的兼容中转站点：
```bash
export OPENAI_API_KEY="sk-..."
# 若使用中转站，只需设置 OPENAI_BASE_URL：
export OPENAI_BASE_URL="https://your-proxy.example.com/v1"
export MAMBA_OPENAI_MODEL="gpt-image-1"
```

---

## 四、 命令行独立出图与批量用法

你也可以脱离 Agent 对话，直接把脚本当作命令行工具批量生成牢图：

```bash
# 1. 仅预览构建好的提示词和参考图 JSON（不消费 API 额度）
python skills/mamba-meme-generator/scripts/mamba_prompt_builder.py \
  --input ./my_character.png \
  --mode standard-blend

# 2. 自动选择可用后端直接生成新牢图
python skills/mamba-meme-generator/scripts/mamba_prompt_builder.py \
  --input ./my_character.png \
  --mode heavy-athlete \
  --props "手中长剑换成康师傅冰红茶巨剑，右手抓一颗斯伯丁篮球" \
  --execute \
  --out ./my_character_mamba.png

# 3. 即使当前插件开关为 off，也可以用 --force 单次强制运行
python skills/mamba-meme-generator/scripts/mamba_prompt_builder.py \
  --input ./my_character.png \
  --execute --force --out ./forced_mamba.png
```

---

## 五、 常见问题排障 (FAQ)

1. **为什么生成的角色被剃成了光头？**
   - 检查生图时是否遗漏传入原图（Image 1），或者在 `--keep` 参数中未写明“前刘海遮挡层级”。默认 `standard-blend` 档位会强制声明“严禁剃成光头”；如果模型仍容易误改，可在对话中补充：`严格保留原图前刘海覆盖额头，不要变成光头`。
2. **为什么输出图变成了左右两半拼图？**
   - 这是部分生图模型被第 3 张少样本左右对比卡（`*_pair.png`）带偏导致。只需在命令中加 `--no-pair-card`（仅挂载原图 + `mamba_base.png` 两张参考图）即可彻底避免。
3. **Windows 下运行 `python` 报错 `[Errno 22]` 或弹出微软商店？**
   - Windows 10/11 默认将 `python.exe` 指向 Microsoft Store 占位符。请使用 `py -3 install.py`，或在“设置 -> 应用 -> 高级应用设置 -> 应用执行别名”中关闭 `python.exe` / `python3.exe` 别名。
4. **插件已切换为 `off`，为什么脚本退出码是 `4`？**
   - 这是预期行为：退出码 `4` 代表开关当前处于关闭状态，用于拦截误触发的自动生图。运行 `/mamba on`（或 `./mamba.sh on`）后恢复，或临时加 `--force`。

---

## 六、 发布到 GitHub 快捷命令

如果您准备将本插件库上传到自己的 GitHub 仓库分享给社区，只需在 `mamba-meme-plugin` 根目录执行：

```bash
git init
git add .
git commit -m "feat: release Mamba Meme Generator v1.1.0 with showcase gallery & /mamba toggle"
git branch -M main
git remote add origin https://github.com/dfgertg/mamba-meme-plugin.git
git push -u origin main
```
