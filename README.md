<div align="center">
  <img src="./assets/logo.svg" width="120" alt="Mamba Meme Generator Logo" />
  <h1>星穹铁道牢图生成插件</h1>
  <p><b>基于 28 组原图-牢图视觉规律提炼的跨 Agent 通用生图插件包 · 支持一键开启/关闭 <code>/mamba</code> 指令</b></p>
  <p>
    <img src="https://img.shields.io/badge/Version-1.1.0-FDB927?style=flat-square&labelColor=552583" alt="Version 1.1.0" />
    <img src="https://img.shields.io/badge/Python-3.9%2B%20Zero--Deps-3776AB?style=flat-square" alt="Python 3.9+ Zero-Deps" />
    <img src="https://img.shields.io/badge/License-MIT-2ea44f?style=flat-square" alt="License MIT" />
    <img src="https://img.shields.io/badge/Agent-Multi--Agent%20Compatible-blueviolet?style=flat-square" alt="Multi-Agent Compatible" />
  </p>
</div>

---

**星穹铁道牢图生成插件 (`mamba-meme-generator`)** 是一套专为多模态生图 AI Agent 打造的通用插件与技能包。它从 **28 组经典角色原图与牢图对照样本** 以及 **曼巴通用定妆照素材** 中提炼出 6 大视觉改造铁律与 8 套少样本转换对照卡，让任意生图大模型不再“盲目把角色剃成光头”，而是精准保留原有刘海遮挡、二次元发光彩瞳与画风笔触，实现全身皮肤统一曼巴化、紫金 24 号球衣换装、康师傅冰红茶/斯伯丁篮球道具替换以及全画面无死角传染。

---

## ✨ 实测成品效果展厅 (Showcase Gallery)

以下全部演示图均由 **AI 生图 Agent 挂载本插件后直接生成**：

### 板块 A：同一原图 · 双档位对比展示

<table>
  <tr>
    <td width="50%" align="center">
      <img src="./docs/showcase/01_trio_standard_blend.jpg" alt="御三家群像 标准精修融合档" />
      <br />
      <b><code>standard-blend</code>（标准精修融合档 · 默认）</b>
      <br />
      <sub>保留粉发蓝粉瞳、灰发金瞳、黑发侧脸与原装服饰书本；全员裸露面部、脖颈与手指同步深棕化并露上排白牙微笑。</sub>
    </td>
    <td width="50%" align="center">
      <img src="./docs/showcase/02_trio_heavy_lakers24.jpg" alt="御三家群像 重度紫金24号球衣档" />
      <br />
      <b><code>heavy-athlete</code>（重度紫金 24 号球衣全开档）</b>
      <br />
      <sub>切换湖人紫金对半背景，全员换穿 <code>LAKERS 24</code> 黄球衣；左持康师傅冰红茶、中捧斯伯丁篮球、右臂印皇冠纹身。</sub>
    </td>
  </tr>
</table>

### 板块 B：单人高精立绘与复杂光影海报

<table>
  <tr>
    <td width="33.3%" align="center">
      <img src="./docs/showcase/03_bride_wink_blend.jpg" alt="昔涟 Wink 精修融合" />
      <br />
      <b>昔涟（保头纱 + Wink 眨眼）</b>
      <br />
      <sub>保留半透明蕾丝头纱、左眼紫粉彩瞳与右眼俏皮 Wink 弯睫毛，脸颈肩胸与前景修长手臂无缝深棕化。</sub>
    </td>
    <td width="33.3%" align="center">
      <img src="./docs/showcase/04_firefly_poster.jpg" alt="流萤海报" />
      <br />
      <b>流萤海报（渐变彩瞳融合）</b>
      <br />
      <sub>保留银白发带与蓝粉渐变二次元大眼，下半脸融合曼巴宽鼻露白牙笑，肩颈手掌同步深棕。</sub>
    </td>
    <td width="33.3%" align="center">
      <img src="./docs/showcase/05_kafka_poster.jpg" alt="卡芙卡海报" />
      <br />
      <b>卡芙卡海报（齐刘海 + 蛛网颈纹）</b>
      <br />
      <sub>保留紫粉齐刘海、彩瞳与胸颈蛛网纹身，深棕胡茬微笑，双手与胸颈裸露皮肤同步黑皮化。</sub>
    </td>
  </tr>
  <tr>
    <td width="33.3%" align="center">
      <img src="./docs/showcase/06_baita_poster.jpg" alt="白塔三世" />
      <br />
      <b>白塔三世（十字星瞳保留）</b>
      <br />
      <sub>保留蝴蝶结发饰与发光十字星瞳，深棕笑脸配比耶手指、指甲油与香肩光影。</sub>
    </td>
    <td width="33.3%" align="center">
      <img src="./docs/showcase/07_xuanquan_dragon.jpg" alt="玄全龙女" />
      <br />
      <b>玄全龙女（大面积露背光影）</b>
      <br />
      <sub>保留白发、红龙角、精灵耳与金瞳，回眸露齿笑与大面积裸露后背光影自然重绘。</sub>
    </td>
    <td width="33.3%" align="center">
      <img src="./docs/showcase/08_longjing_rose.jpg" alt="龙晶哥特玫瑰" />
      <br />
      <b>龙晶哥特玫瑰（遮眼玫瑰保留）</b>
      <br />
      <sub>保留右眼玫瑰遮挡与左眼紫瞳，高举右手、持花左手与镂空肩胸同步深棕化。</sub>
    </td>
  </tr>
  <tr>
    <td width="33.3%" align="center">
      <img src="./docs/showcase/09_wanderer_side.jpg" alt="失乡客" />
      <br />
      <b>失乡客（2/3 侧脸长刘海遮挡）</b>
      <br />
      <sub>精准贴合三分之二侧脸透视，长刘海发丝压住额头，敞领胸口纹身无缝融合。</sub>
    </td>
    <td colspan="2" align="center">
      <sub>💡 所有单人海报均自动保留了原画风笔触、发光特效、角色标题排版与发饰遮挡关系，真正做到“一眼认出是谁，又一眼看出曼巴灵魂”。</sub>
    </td>
  </tr>
</table>

### 板块 C：无脸概念神明 & 跨次元无死角传染

<table>
  <tr>
    <td width="50%" align="center">
      <img src="./docs/showcase/10_terminus_cage_24.jpg" alt="末王 铁笼栅栏透脸" />
      <br />
      <b>末王（<code>faceless-cage</code> 铁笼透脸 + 小人传染）</b>
      <br />
      <sub>顶部铁笼栅栏缝隙后透出微笑曼巴大脸，躯干斗篷印立体紫白 <code>LAKERS 24</code>；<b>右下角剑刃上的极小白衣剑士也同步顶着光头曼巴头！</b></sub>
    </td>
    <td width="50%" align="center">
      <img src="./docs/showcase/11_cosplay_chibi_contagion.jpg" alt="三次元Cosplay与Q版贴纸跨次元传染" />
      <br />
      <b>三次元 Cosplay + 腿部 Q 版贴纸（跨次元传染）</b>
      <br />
      <sub>真人回眸与全身肤色自然曼巴化的同时，<b>大腿上的二次元 Q 版贴纸小人也同步变成紫瞳黑皮露白牙笑！</b></sub>
    </td>
  </tr>
</table>

---

## ⚡ 一键开启 / 关闭与模式切换 (`/mamba` Switch)

插件自带跨平台共享的状态开关，状态持久化在 `~/.mamba-meme/state.json`（Windows 为 `%USERPROFILE%\.mamba-meme\state.json`）。**切换后立即生效，无需重启 Agent**。

| 聊天斜杠指令 | 中文快捷口令 | 终端脚本命令 (`mamba.sh` / `mamba.bat`) | 效果说明 |
| :--- | :--- | :--- | :--- |
| `/mamba on` | `牢图开` / `开启牢图` | `./mamba.sh on` 或 `mamba.bat on` | **🟢 默认开启**：仅在你说“做成牢图/曼巴化”时触发 |
| `/mamba auto` | `牢图自动模式` | `./mamba.sh auto` | **🟡 自动模式**：发来的每张图都默认做成牢图 |
| `/mamba off` | `牢图关` / `关闭牢图` | `./mamba.sh off` | **🔴 彻底关闭**：完全不触发牢图流程，零干扰日常工作 |
| `/mamba toggle`（或 `/mamba`） | `牢图切换` | `./mamba.sh toggle` | **开 ⇄ 关 一键翻转** |
| `/mamba status` | `牢图状态` | `./mamba.sh status` | 查看当前开关状态、默认档位与状态文件路径 |
| `/mamba mode <档位>` | `牢图切换档位 <档位>` | `./mamba.sh mode heavy-athlete` | 持久化修改默认改造档位（如设为重度 24 号球衣档） |

---

## 🚀 快速安装（一键脚本 + 8 大主流 AI Agent 分平台教程）

### 方法一：零依赖一键自动检测安装（推荐）

无需安装任何第三方 Python 包（仅依赖 Python 3.9+ 标准库）：

```bash
git clone https://github.com/dfgertg/mamba-meme-plugin.git
cd mamba-meme-plugin

python install.py              # 自动识别本机已安装的 Agent 并配置技能与 /mamba 指令
python install.py --list       # 查看本机检测到的 Agent 环境
python install.py --uninstall  # 一键干净卸载
```

> Windows 用户若遇到系统提示未找到 `python`，可使用 `py -3 install.py`；macOS / Linux 若仅安装 `python3`，请用 `python3 install.py`。

---

### 方法二：8 大主流 AI Agent 专属安装指南

<details open>
<summary><b>1. Google Antigravity (AGY)</b></summary>

- **一键脚本安装**：
  ```bash
  python install.py --agent antigravity
  ```
- **手动安装**：将整个仓库文件夹复制到：
  - 全局插件目录：`~/.gemini/config/plugins/mamba-meme-plugin`（Windows：`%USERPROFILE%\.gemini\config\plugins\mamba-meme-plugin`）
  - 或项目局部目录：`<你的项目>/.agents/plugins/mamba-meme-plugin`
- 安装后可在 Antigravity Customizations 面板直接查看、启用/禁用，或直接在对话中使用 `/mamba on|off|auto`。

</details>

<details>
<summary><b>2. Claude Code</b></summary>

- **方式 A（Plugin Marketplace 安装）**：
  ```text
  /plugin marketplace add dfgertg/mamba-meme-plugin
  /plugin install mamba-meme-generator@mamba-meme
  ```
- **方式 B（本地目录直接挂载运行）**：
  ```bash
  claude --plugin-dir ./mamba-meme-plugin
  ```
- **方式 C（一键脚本写入全局目录）**：
  ```bash
  python install.py --agent claude
  ```
  会自动部署 `~/.claude/skills/mamba-meme-generator`、`~/.claude/skills/mamba-switch`、`~/.claude/agents/mamba-artist.md` 与 `~/.claude/commands/mamba.md`（原生支持 `/mamba` 斜杠命令）。

</details>

<details>
<summary><b>3. Cursor</b></summary>

- **全局安装**：
  ```bash
  python install.py --agent cursor
  ```
  自动部署至 `~/.cursor/skills/` 与 `~/.cursor/commands/mamba.md`。
- **项目级安装（额外生成 Always-Apply `.mdc` 规则）**：
  ```bash
  python install.py --agent cursor --project /path/to/your-project
  ```
  会同时写入 `<项目>/.cursor/rules/mamba-meme.mdc`，实现开箱即用的 `/mamba` 开关拦截。

</details>

<details>
<summary><b>4. OpenAI Codex (CLI & App)</b></summary>

```bash
python install.py --agent codex
```
自动部署到 `~/.codex/skills/`、`~/.agents/skills/`（兼容 Codex 新版通用发现目录）以及 `~/.codex/prompts/mamba.md`。

</details>

<details>
<summary><b>5. Gemini CLI (<code>@google/gemini-cli</code>)</b></summary>

- **原生扩展命令安装（推荐）**：
  ```bash
  gemini extensions install https://github.com/dfgertg/mamba-meme-plugin
  # 或在仓库本地目录执行：
  gemini extensions install .
  ```
- **或使用脚本安装**：
  ```bash
  python install.py --agent gemini-cli
  ```
  仓库根目录已内置 `gemini-extension.json`、`GEMINI.md` 与 `commands/mamba.toml`，安装后原生支持 `/mamba` 指令。

</details>

<details>
<summary><b>6. Windsurf</b></summary>

```bash
python install.py --agent windsurf
# 或仅针对当前项目：
python install.py --agent windsurf --project /path/to/your-project
```
自动部署技能到 `~/.codeium/windsurf/skills/` 并生成全局工作流 `global_workflows/mamba.md`。

</details>

<details>
<summary><b>7. Cline / Roo Code</b></summary>

```bash
python install.py --agent cline    # 部署至 ~/.cline/skills/
python install.py --agent roo      # 部署至 ~/.roo/skills/ 及 ~/.roo/commands/mamba.md
```

</details>

<details>
<summary><b>8. WorkBuddy / OpenClaw / GitHub Copilot / 通用 Agent Skills 标准</b></summary>

```bash
python install.py --agent universal
```
自动将 `mamba-meme-generator` 与 `mamba-switch` 写入通用标准路径 `~/.agents/skills/`（加 `--project` 则写入 `<项目>/.agents/skills/`），任何支持 Agent Skills 开放标准的客户端均可直接识别。

</details>

---

## 🎨 生图后端配置与使用指南

### 场景 A：Agent 自带原生生图工具（零配置开箱即用）
如果您使用的是 **Google Antigravity（内置 `image-generator`）** 或已配置图像生成 MCP/插件的客户端，**无需任何额外 API Key**，直接发图对话即可。

### 场景 B：代码/终端型 Agent 外接生图 API
如果宿主 Agent（如 Claude Code、Codex、Gemini CLI、Cline）本身没有内置画图工具，脚本 `mamba_prompt_builder.py --execute` 会自动按以下优先级调用生图后端：

1. **`gemini-api` CLI**（首选，默认模型 `gemini-nano-banana-2.1`）
2. **Google Gemini REST API**：设置环境变量 `GEMINI_API_KEY`（可选 `GEMINI_BASE_URL`、`MAMBA_GEMINI_MODEL`）
3. **OpenAI 兼容图像编辑接口 (`/images/edits`)**：设置环境变量 `OPENAI_API_KEY`（支持官方 `gpt-image-1` 及第三方中转代理 `OPENAI_BASE_URL`、`MAMBA_OPENAI_MODEL`）

> 详细环境变量设置（PowerShell / Bash）与命令行独立调用方法，请参阅 [**📖 完整安装与进阶使用手册 (`docs/INSTALL_AND_USAGE.md`)**](./docs/INSTALL_AND_USAGE.md)。

### 8 大预设改造档位速查

| 档位代号 | 适用主体 / 场景 | 核心视觉效果 |
| :--- | :--- | :--- |
| **`standard-blend`** *(默认)* | 绝大多数动漫/游戏立绘、半身像、CG | 保前刘海与二次元发光彩瞳 + 曼巴鼻嘴笑 + 全身裸露皮肤同步深棕 |
| **`portrait-icetea`** | 半遮面/大特写 + 小人互动构图 | 长刘海下嵌深棕露齿笑脸 + 前景手塞康师傅冰红茶 |
| **`meme-contrast`** | 追求贴脸 P 图鬼畜喜剧感 | 保留白皙二次元四肢身体，仅在刘海下无缝嵌入写实曼巴笑脸 |
| **`heavy-athlete`** | 战斗动态立绘 / 重度紫金球衣版 | 换穿 `LAKERS 24` 黄球衣球裤 + 康师傅冰红茶（或巨剑）+ 斯伯丁篮球 |
| **`full-mannequin`** | 全身跃起姿势 + 伴生无头假人 | 主角重绘为同姿势立绘风 24 号光头曼巴 + 无头人偶全长出曼巴头 |
| **`mascot-starry`** | 动物吉祥物 / 萌宠小兽 | 保彩色星星大眼与呆毛 + 脸盘填满深棕宽鼻白牙笑 + 耳蜗套娃嵌脸 |
| **`multi-mask`** | 多面具 / 多分身群像 | 每个面具按原喜怒惊讶情绪一一替换为不同表情的曼巴真脸 |
| **`faceless-cage`** | 无脸建筑 / 铁笼头盔剪影 | 铁窗栅栏缝隙后透出微笑曼巴大脸 + 斗篷胸膛印 `LAKERS 24` |

### 常用对话示例
- `@[角色图.png] 把这张图做成牢图`
- `@[角色图.png] 用 heavy-athlete 档位牢化，背景改成湖人紫金撞色，手里拿冰红茶和篮球`
- `@[海报图.png] 做成白身黑脸反差风牢图，不要改变四肢肤色`
- `/mamba auto`（开启发图自动牢化模式，之后直接甩图即可）
- `/mamba off`（需要认真写代码时一键安静关闭）

---

## 🧬 核心视觉规律摘要（6 大铁律）

1. **前刘海遮挡与二次元彩瞳保留定律**：严禁盲目剃光头！优先保原发型前刘海遮挡层级、头饰与二次元发光彩瞳，仅融合眉骨以下骨相。
2. **裸露皮肤同步 vs 贴脸反差双轨制**：标准档脸颈手腿全变深棕；反差档故意保留白皙身体与黑脸制造对比。
3. **全画面无死角传染定律**：背景路人、传送门小人、剑刃小剑士、Cosplay 腿部贴纸、画纸草图统统同步牢化。
4. **三大灵魂梗道具替换**：饮品/武器 $\rightarrow$ 康师傅冰红茶；空手/月环 $\rightarrow$ 斯伯丁篮球；服饰/背景 $\rightarrow$ 湖人 `LAKERS 24` 与天蓝/紫金底。
5. **萌宠吉祥物转译**：大星瞳萌宠保星瞳填黑脸；黑豆眼小动物保兽鼻，换真人半眯眼与歪嘴白牙笑。
6. **无脸与多眼转译**：铁笼栅栏后透微笑大脸；全身多眼异形神明一对一替换真人单眼特写。

---

## 📂 仓库目录结构

```text
mamba-meme-plugin/
├── install.py                          # 跨 9 大主流 Agent 一键安装/卸载脚本（零依赖）
├── mamba.bat / mamba.sh                # Windows / macOS / Linux 终端快捷开关
├── plugin.json                         # Google Antigravity 原生插件清单
├── .claude-plugin/                     # Claude Code 插件与 Marketplace 清单
├── gemini-extension.json / GEMINI.md   # Gemini CLI 原生扩展清单与上下文
├── commands/                           # Claude Code / Cursor / Gemini CLI 斜杠命令 (/mamba)
├── agents/mamba-artist.md              # 专职牢图生图子智能体定义
├── rules/AGENTS.md                     # 全局路由与开关前置拦截规则
├── assets/logo.svg                     # 紫金 24 号矢量图标
├── docs/
│   ├── INSTALL_AND_USAGE.md            # 进阶配置、环境变量与排障手册
│   └── showcase/                       # 11 张插件实测成品效果展示图
└── skills/
    ├── mamba-switch/SKILL.md           # 一键开关技能 (/mamba on|off|auto|status)
    └── mamba-meme-generator/
        ├── SKILL.md                    # 核心 4 步工作流与 7 维视觉诊断手册
        ├── resources/
        │   ├── mamba_base.png          # 曼巴通用定妆照基准锚点
        │   └── few_shot_pairs/         # 8 大流派 [左原图 | 右牢图] 少样本对照卡
        ├── references/
        │   ├── transformation-catalog.md  # 28 组样本全量视觉规则字典
        │   └── prompt-templates.md        # 跨生图大模型中英双语提示词模板
        └── scripts/
            ├── mamba_toggle.py            # 状态机与开关 CLI
            └── mamba_prompt_builder.py    # 提示词构建与多后端生图执行器
```

---

## ⚠️ 免责声明与开源协议

- 本项目仅供娱乐二创、梗图文化研究与多模态 Agent Prompt 工程学习使用，请尊重原作者版权，勿用于恶意侵权或商业盈利。
- 基于 [**MIT License**](./LICENSE) 开源，欢迎 Star、Fork 与提交 PR 贡献更多有趣流派！
