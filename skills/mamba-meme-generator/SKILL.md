---
name: mamba-meme-generator
description: >-
  Use this skill whenever the user wants to turn an input character, illustration,
  game splash art, screenshot, mascot, group poster, mecha, or abstract entity into
  a "牢图" (Mamba Meme / 曼巴化 / 牢大化 / 科比24号紫金二创梗图). Provides distilled
  visual transformation laws from 28 canonical Original-to-Mamba pairs, bundled Mamba
  universal reference assets, few-shot visual transformation cards, and multi-backend
  image generation prompts & scripts.
---

# 星穹铁道牢图生成插件 (Mamba Meme Generator)

本技能将任意输入图片按照中文互联网**“牢图（曼巴化 / 牢大化）”**二创视觉体系，驱动多模态生图大模型转化为地道、传神、构图严丝合缝的新牢图。

---

## 零、 一键开关状态前置检查（每次调用必查）

本插件与 [`mamba-switch`](../mamba-switch/SKILL.md) 共享全局开关状态文件 `~/.mamba-meme/state.json`（Windows 为 `%USERPROFILE%\.mamba-meme\state.json`，文件不存在时默认 `status: "on"`, `default_mode: "standard-blend"`）：

- 若用户发送 `/mamba on|off|auto|toggle|status|mode <档位>` 或口令“牢图开 / 牢图关 / 牢图自动模式 / 牢图状态”：直接运行 `python "./scripts/mamba_toggle.py" <参数>` 并原样回复状态，**不要生成图片**。
- 在开始生图前检查 `status`：
  - `"off"` $\rightarrow$ **立即中止牢图生图流程**，告知用户：“🔴 牢图插件当前已关闭，发送 `/mamba on`（或说‘牢图开’）即可重新开启。”
  - `"on"` $\rightarrow$ 正常按下方四步工作流执行；若用户未指定风格档位，默认采用状态文件中的 `default_mode`。
  - `"auto"` $\rightarrow$ 自动牢化模式，用户发送任意图片且无其他冲突指令时默认按 `default_mode` 生成牢图。

---

## 一、 内置核心素材库（生图必挂参考）

所有素材均位于本技能目录的 `./resources/` 下（提供通用 `.png` 格式，适配所有生图 API 与子智能体）：

1. **曼巴通用基准素材（必挂锚点）**：
   - [`./resources/mamba_base.png`](./resources/mamba_base.png)（另有同源 [`mamba_base.webp`](./resources/mamba_base.webp)）
   - **视觉基因提取项**：深棕色黑人肤色（Rich dark brown skin）、宽阔立体的鼻翼与鼻头（broad nose）、饱满苹果肌与法令纹、**标志性咧嘴露上排整齐白牙的温暖/戏谑微笑**、圆润下巴、**洛杉矶湖人主场明黄色紫边 V 领 `LAKERS 24` 球衣**、右大臂皇冠纹身、**摄影棚纯天蓝色定妆照背景（`#2B82B8`）**。
2. **8 大流派黄金少样本左右对比卡（`[左：原图 | 右：牢图]`，按主体类型选挂 1 张）**：
   - [`01_standard_anime_blend_pair.png`](./resources/few_shot_pairs/01_standard_anime_blend_pair.png)：常规动漫人形标准精修（保前刘海+保二次元发光彩瞳+曼巴下半脸骨相+全身裸露皮肤同步深棕+背景副角色传染）
   - [`02_portrait_hair_icetea_pair.png`](./resources/few_shot_pairs/02_portrait_hair_icetea_pair.png)：半遮面/特写构图（长刘海遮挡下嵌深棕露齿笑脸+前景小人手里塞康师傅冰红茶）
   - [`03_face_paste_contrast_pair.png`](./resources/few_shot_pairs/03_face_paste_contrast_pair.png)：经典表情包贴脸反差（保留白皙二次元身体四肢，仅在刘海下无缝嵌入写实深棕曼巴笑脸）
   - [`04_heavy_jersey_icetea_bball_pair.png`](./resources/few_shot_pairs/04_heavy_jersey_icetea_bball_pair.png)：重度运动员套装（保留角色白发+换穿 `LAKERS 24` 黄球衣球裤+大剑变康师傅冰红茶巨剑+空手拿斯伯丁篮球+左紫右黄背景）
   - [`05_full_athlete_mannequins_pair.png`](./resources/few_shot_pairs/05_full_athlete_mannequins_pair.png)：全身动作重绘与无头人偶补头（主角按原姿势重绘为立绘风24号光头曼巴+周围3个无头假人全部长出光头曼巴脑袋）
   - [`06_mascot_starry_eyes_pair.png`](./resources/few_shot_pairs/06_mascot_starry_eyes_pair.png)：大眼萌宠吉祥物（保留水汪汪星星二次元大眼与额头呆毛，小脸盘填满深棕宽鼻白牙笑+大耳蜗空白区套娃嵌脸）
   - [`07_multi_mask_expressions_pair.png`](./resources/few_shot_pairs/07_multi_mask_expressions_pair.png)：多面具/分身群像（每个面具按原本喜怒惊讶情绪一一替换为对应表情的曼巴脸）
   - [`08_faceless_cage_lakers24_pair.png`](./resources/few_shot_pairs/08_faceless_cage_lakers24_pair.png)：无脸建筑/铁笼头盔剪影（顶部栅栏铁窗缝隙后透出微笑曼巴大脸 + 下方躯干斗篷正面印紫白 `LAKERS 24`）

---

## 二、 标准四步生图工作流

### Step 1：输入原图 7 维视觉诊断（严禁跳过看图直接盲生！）

先使用看图工具（如 `read_file` 或多模态视觉分析）读取用户输入的原图，逐项确认：
1. **主体类别**：属于 **A.常规人形** / **B.萌宠动物** / **C.多主体群像或召唤物** / **D.无脸头盔或栅栏建筑** / **E.多眼或大光环异形神明** / **F.全身动态动作立绘** 中的哪一类（可复合）？
2. **视角与旋转矫正**：头部是正脸、侧脸、仰视还是俯视？**若人物头朝下倒吊（180°颠倒），生图时应先将其回正为正立视角再融合曼巴笑脸**。
3. **发型与头饰遮挡锚点**：识别发色、前刘海每一缕发丝的遮挡位置、呆毛、发箍、礼帽、兔耳/兽耳、皇冠、独眼罩、耳坠——**常规改造中必须 100% 原样保留并自然压在额头上方，严禁无故剃成光头**！
4. **眼睛保留策略**：若角色拥有极具辨识度的二次元大眼睛、发光彩瞳、爱心瞳/星瞳/十字瞳，**默认保留原二次元彩瞳**，仅重绘眼周肤色与下半张脸；若脸部极小、纯侧脸留白或用户指定“P图贴脸风”，则嵌入完整写实曼巴眉眼。
5. **裸露皮肤清单**：盘点画面中所有暴露在衣物外的皮肤（脸、脖子、锁骨、肩膀、手臂、手掌、大腿、小腿），以便在标准档中统一转为深棕色，避免漏改导致穿帮。
6. **道具与几何图形替换点**：
   - 手持奶茶/咖啡/罐头/药水/酒杯 $\rightarrow$ 替换为**康师傅冰红茶（黄橙色瓶装或纸盒装）**；
   - 空着伸出的手掌 $\rightarrow$ 可塞入一瓶**康师傅冰红茶**或一颗**斯伯丁篮球（Spalding Basketball）**；
   - 重度模式下手持大剑/长杖 $\rightarrow$ 替换为**康师傅冰红茶巨剑**；
   - 画面中环绕的发光圆球、月亮/月牙光环、法球 $\rightarrow$ 替换为**篮球（或月相切口篮球）**。
7. **全画面传染扫描（Contagion Scan）**：检查背景是否有副角色、传送门小人、气泡宠物、无头人偶，甚至**桌面上画纸/相框里的简笔画人物或动物**——凡是有脸或成对五官的次要主体，**必须全部同步牢化**！

---

### Step 2：路由至对应的改造档位与规律

若用户未特别指定风格，按以下默认优先级匹配（完整 28 组原型映射字典见 [`./references/transformation-catalog.md`](./references/transformation-catalog.md)）：

| 档位代号 | 适用场景 | 核心视觉变换法则 | 推荐少样本参考卡 |
| :--- | :--- | :--- | :--- |
| **`standard-blend`**<br>*(默认首选)* | 绝大多数动漫/游戏人形立绘、半身像、CG截图 | **100%保原画风笔触、背景、服装、发型前刘海与二次元发光彩瞳**；眉骨、宽鼻翼、法令纹、露上排整齐白牙微笑重绘为曼巴骨相；**全身所有裸露皮肤（脸/颈/手/腿）同步改为深棕色**；手持饮品换康师傅冰红茶；副角色同步传染。 | `01_standard_anime_blend_pair.png` 或 `02_portrait_hair_icetea_pair.png` |
| **`meme-contrast`**<br>*(表情包反差档)* | 用户要求“P图感/贴脸表情包/白身黑脸反差”或躺姿远景 | **保持原本白皙的二次元身体与四肢肤色不变**，仅在原有前刘海遮挡下方无缝嵌入写实深棕色曼巴微笑全脸（或吐舌笑脸）；可选裁剪为半身/大头特写，背景可换 `mamba_base` 同款纯天蓝定妆照底（`#2B82B8`）。 | `03_face_paste_contrast_pair.png` |
| **`heavy-athlete`**<br>*(重度球衣道具档)* | 用户要求“重度牢化/穿球衣/冰红茶篮球拉满”或全身动作立绘 | 保留原角色发型（或直接将主体重绘为同姿势二次元立绘风24号光头曼巴）；**换穿湖人明黄色紫边 `LAKERS 24` 球衣球裤**（右臂皇冠纹身）；武器换冰红茶巨剑/手持冰红茶+篮球；背景换左紫右黄、纯天蓝底，或在夜空叠加半透明巨型曼巴微笑虚影。 | `04_heavy_jersey_icetea_bball_pair.png` 或 `05_full_athlete_mannequins_pair.png` |
| **`special-entity`**<br>*(萌宠/群像/无脸异形档)* | 输入图为萌宠动物、多面具群像、无脸建筑头盔、多眼异形神明 | • **星瞳萌宠**：保彩色大星瞳与呆毛，脸盘填满深棕宽鼻白牙笑，大耳蜗/帽檐空白区嵌分身脸。<br>• **黑豆眼动物**：保兽鼻与毛色，卡通眼换真人半眯黑眼眶+兽鼻下贴歪嘴白牙笑。<br>• **多面具/群像**：每张面具按原情绪换成大笑/O型嘴惊讶/斜视/嘟嘴等不同曼巴表情；无头假人长出光头曼巴头。<br>• **无脸栅栏/头盔**：栅栏铁窗或面甲黑洞后透出微笑曼巴脸 + 胸口斗篷印 `LAKERS 24`。<br>• **多眼/光环神明**：全身异形眼全换真实黑人单眼，背后大光环换巨型曼巴大头照，衣带印 `LAKERS 24`。 | `06_mascot_starry_eyes_pair.png`、`07_multi_mask_expressions_pair.png` 或 `08_faceless_cage_lakers24_pair.png` |

---

### Step 3：组装多图参考并调用生图大模型

详细的中英双语分档位 Prompt 模板见 [`./references/prompt-templates.md`](./references/prompt-templates.md)。也可直接运行零依赖辅助脚本 [`./scripts/mamba_prompt_builder.py`](./scripts/mamba_prompt_builder.py) 自动构建提示词或直接调 API 出图。

按当前 Agent 宿主所具备的生图能力，优先按以下顺序调用：

#### 方式 A：宿主内置生图子智能体 / 原生生图工具（如 Antigravity `image-generator`、Seedream、GPT-Image 工具）
- **传入参考图**：
  1. 用户的输入原图（作为构图、姿势、发型、服装与画风基底 Input Image 1）；
  2. 本技能内置的 `resources/mamba_base.png`（作为曼巴面部骨相、深棕肤色、露白牙微笑及 `LAKERS 24` 球衣特征参考 Input Image 2）；
  3. 对应档位的 `resources/few_shot_pairs/<selected>_pair.png`（可选，作为 `[左原图 -> 右牢图]` 转换尺度示范 Input Image 3）。
- **提示词要点**：明确写出**【严格保留项】**（姿势、构图、画风笔触、具体发色与前刘海遮挡、具体瞳色、保留的服饰）与**【精准改造项】**（深棕肤色覆盖的具体裸露部位、宽鼻梁+露上排整齐白牙微笑、冰红茶/篮球/24号球衣替换位置、副角色同步改造位置）。

#### 方式 B：`gemini-api` CLI（支持多图输入编辑，推荐模型 `gemini-nano-banana-2.1` 或 `gemini-3-pro-image`）
```bash
gemini-api image "<组装好的精细牢化编辑指令 Prompt>" \
  -m gemini-nano-banana-2.1 \
  -i "<用户输入原图绝对路径>" \
  -i "<插件路径>/skills/mamba-meme-generator/resources/mamba_base.png" \
  -i "<插件路径>/skills/mamba-meme-generator/resources/few_shot_pairs/01_standard_anime_blend_pair.png" \
  --out "<输出新牢图路径.png>"
```

#### 方式 C：Python 一键构建 / 直接执行脚本（适配 `gemini-api` CLI / `GEMINI_API_KEY` REST / `OPENAI_API_KEY` REST）
```bash
# 仅生成结构化 Prompt 与参考图挂载清单 JSON（供任意 Agent 消费）：
python "<插件路径>/skills/mamba-meme-generator/scripts/mamba_prompt_builder.py" \
  --input "<用户输入原图>" \
  --mode standard-blend \
  --keep "银白双马尾、前刘海遮挡、礼帽、紫粉色发光二次元大眼睛、红黑礼服" \
  --skin-parts "脸部、脖颈、左手手掌、双腿裸露皮肤" \
  --props "右上角传送门副角色同步换深棕露齿笑脸"

# 若已配置 gemini-api CLI 或 GEMINI_API_KEY / OPENAI_API_KEY，直接加 --execute --out 一键生图：
python "<插件路径>/skills/mamba-meme-generator/scripts/mamba_prompt_builder.py" \
  --input "<用户输入原图>" \
  --mode standard-blend \
  --keep "..." --skin-parts "..." --props "..." \
  --execute --out "./output_mamba.png"
```

---

### Step 4：成图 5 项视觉质检（QA Checklist）

生成新牢图后，**必须用看图工具读取生成结果进行核验**：
1. **刘海与头饰完整度**：除全身运动员重绘档外，原角色的前刘海是否依然自然覆盖在深棕额头上方？（若被误剃成光头，需强调 `keep the exact original bangs and hair fully intact overlapping the forehead` 重生）。
2. **曼巴三大灵魂特征**：宽鼻翼、露出一排洁白上排牙齿的标志性笑容、深棕色肤色是否一眼可辨？
3. **肤色一致性**：`standard-blend` 档下，露出的手、脖子、腿是否已与脸部同步变成深棕色（无遗漏白手/白腿）？`meme-contrast` 档下，是否保持了白皙身体与黑脸的反差？
4. **梗道具与传染完整性**：指定的康师傅冰红茶、篮球、`LAKERS 24` 字样，以及背景小人/宠物/画中画是否均已到位？
5. **无参考拼接污染**：确保输出图是**单张完整的新牢图**，没有把少样本对比卡的左右分屏拼进最终画面（Prompt 中务必声明 `Output ONLY a single transformed image matching the exact aspect ratio and framing of Input Image 1, NOT a side-by-side comparison`）。
