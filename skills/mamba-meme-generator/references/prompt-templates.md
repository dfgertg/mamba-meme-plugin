# 跨生图大模型牢图提示词模板库 (Mamba Meme Prompt Templates)

本模板库专为支持**多参考图输入 / 图像编辑（Multi-Image Reference / Image-to-Image Editing）**的生图大模型（如 `gemini-nano-banana-2.1`、`gemini-3-pro-image`、Antigravity `image-generator`、`gpt-image-1`、`Flux.1 Kontext`、`Qwen-Image-Edit`、豆包 `Seedream` 等）调优。

> **通用多图挂载约定**：
> - **Image 1 (`<INPUT_IMAGE>`)**：用户输入的待改造原图（构图、动作、画风、背景、发型与服装基底）。
> - **Image 2 (`resources/mamba_base.png`)**：曼巴通用基准素材（提供深棕肤色、宽鼻翼、露上排整齐白牙微笑、法令纹及 `LAKERS 24` 黄色球衣特征）。
> - **Image 3 (`resources/few_shot_pairs/<PAIR>.png`，可选)**：`[左：原图 | 右：牢图]` 视觉转换尺度示范卡。**挂载 Image 3 时，必须在 Prompt 末尾加上防分屏声明**！

---

## 档位 1：标准高精动漫融合档 (`standard-blend`) —— 默认首选

适用：90% 的二次元/游戏角色立绘、CG、截图（参考 `01_standard_anime_blend_pair.png`）。

### 中文生图 Prompt 模板
```text
以图1为基底进行“曼巴化（牢图）”角色改造，参考图2人物的面部骨相、深棕色肤色与标志性露白牙微笑（可参考图3从左到右的融合风格，但最终只输出单张完整图片）：
1. 【严格保留项】：100%保留图1原本的画面构图、背景光影、绘画笔触风格、服装款式，尤其必须完整保留角色的{发型与发色描述，如：银白色双马尾、额前每一缕齐刘海遮挡层级、头顶小礼帽/发饰}，以及角色原本高辨识度的{眼睛描述，如：紫粉色发光二次元大眼睛}，前刘海发丝自然压在额头上方，严禁剃成光头。
2. 【曼巴五官融合】：将角色刘海下方的面部结构（眉骨、宽阔立体的黑人鼻翼与鼻头、明显法令纹、咧嘴微笑露出一排洁白整齐上排牙齿的厚唇、圆润下巴轮廓）自然重绘融合为图2人物的标志性微笑神态，笔触光影与原图二次元厚涂/赛璐璐画风高度统一。
3. 【全身裸露皮肤同步黑皮化】：将画面中角色所有暴露在衣物外的裸露皮肤（包括{裸露部位清单，如：脸部、脖子、锁骨、裸露的手臂与手掌、双腿皮肤}）全部统一改为与脸部一致的深棕色黑人肤色，保留原有的高光与阴影立体感。
4. 【梗道具与副角色传染】：{可选道具与传染项，如：将右手原本拿的饮品替换为黄橙色瓶装“康师傅冰红茶”；将背景右上角的小人物脸部也同步改造成深棕色露白牙笑脸}。
注意：最终仅输出与图1宽高比完全一致的单张改造后成品图，不要输出左右对比拼图。
```

### English Image-Edit Prompt Template
```text
Transform the character in Image 1 into an authentic "Mamba Meme" fusion using the facial bone structure, rich dark-brown skin tone, and iconic white-teeth grin from Image 2 (following the transformation style demonstrated from left to right in Image 3, while outputting ONLY a single final image):
1. [STRICT PRESERVATION]: Preserve 100% of Image 1's original composition, camera angle, background lighting, anime illustration art style, and outfit. Crucially, keep the character's exact {HAIR_AND_HEADWEAR, e.g., silver twin-tails, every strand of front bangs overlapping the forehead, and top hat/accessories} and original distinctive {ANIME_EYES, e.g., glowing purple-pink anime irises} completely intact. Do NOT make the character bald.
2. [MAMBA FACIAL FUSION]: Beneath the preserved front bangs and anime eyes, seamlessly blend and repaint the mid-to-lower facial structure—broad flat-bridged nose with wide nostrils, pronounced smile lines,饱满 cheeks, and the iconic warm grin showing a neat row of bright upper white teeth—matching the unmistakable likeness of the man in Image 2 rendered in Image 1's exact anime shading style.
3. [UNIFIED DARK SKIN TONE]: Convert ALL exposed bare skin of the character ({EXPOSED_SKIN_PARTS, e.g., face, neck, collarbone, bare hands/arms, and bare legs}) into a uniform rich dark-brown African-American skin tone with consistent anime highlights and shadows.
4. [PROPS & CONTAGION]: {OPTIONAL_PROPS_AND_SUBCHARACTERS, e.g., Replace the drink in their hand with a yellow-orange bottle of Master Kong Ice Red Tea (康师傅冰红茶); also apply the same dark-brown grinning Mamba face to the small background character/pet}.
IMPORTANT: Output ONLY a single transformed image matching Image 1's exact framing and aspect ratio, NOT a side-by-side comparison.
```

---

## 档位 2：经典表情包贴脸反差档 (`meme-contrast`)

适用：追求手工 P 图鬼畜喜感、白皙二次元身体配写实黑皮科比脸（参考 `03_face_paste_contrast_pair.png`）。

### 中文生图 Prompt 模板
```text
将图1改造成经典“贴脸反差风”牢图表情包，参考图2人物的写实五官与笑容：
1. 【白身黑脸强反差】：完全保留图1角色的背景、服装以及身体四肢（肩膀、手臂、腿部）原本的白皙二次元肤色丝毫不变！
2. 【刘海下无缝嵌真脸】：严格保留角色原本的{发型与前刘海/头饰描述}遮挡在最上层，按图1头部的倾斜透视角度，在刘海与两侧鬓发围成的脸部区域内，无缝嵌入图2人物的完整深棕色写实正脸（包含写实黑人眉眼、宽鼻头以及露出一排洁白上牙的标志性灿烂笑容），前刘海自然压在深棕色额头上。
3. 【可选构图/道具增强】：{如：保持原背景 / 或将背景替换为与图2一致的纯天蓝色摄影棚定妆照背景(#2B82B8)并聚焦半身；将手中的杯子替换为康师傅冰红茶瓶子}。
仅输出单张改造后的成品图，不要输出对比拼图。
```

---

## 档位 3：重度紫金 24 号球衣道具全开档 (`heavy-athlete`)

适用：全身动态立绘、战斗举剑/跳跃姿势，或用户指定“重度曼巴化/穿湖人球衣”（参考 `04_heavy_jersey_icetea_bball_pair.png` 或 `05_full_athlete_mannequins_pair.png`）。

### 中文生图 Prompt 模板
```text
将图1改造成“重度曼巴运动员套装版”牢图，深度融合图2的湖人24号球衣与人物特征：
1. 【动作与头部】：严格保持图1角色的全身动态姿势不变；头部保留图1标志性的{发色与发型描述，或：直接重绘为图2同款光头微笑科比头颅}，面部为深棕色皮肤、宽鼻翼与露上排白牙的标志性笑容，四肢肌肉与裸露皮肤全部为深棕色运动健将质感（右大臂带皇冠纹身）。
2. 【湖人24号紫金球衣换装】：将原角色的服装改造替换为图2同款洛杉矶湖人队主场明黄色篮球球衣与黄色球裤（紫色V领滚边，胸前印有紫芯白边斜体“LAKERS”字样与醒目的“24”号数字，手臂可配紫色运动护臂）。
3. 【三大灵魂梗道具替换】：
   - {武器/手持物替换：将手中高举的长剑/武器替换为黄橙色“康师傅冰红茶”巨剑（或手中握着一瓶康师傅冰红茶）}；
   - {篮球替换：在另一只张开的手掌中抓着一颗橙棕色黑纹斯伯丁篮球（或将身后的发光圆球/月亮全部替换为篮球）}；
   - {背景改造：保留原背景并在夜空中半透明叠加一张巨大的图2微笑大头虚影 / 或将纯色背景改为左紫(#552583)右黄(#FDB927)湖人紫金撞色背景}。
4. 【随从/人偶传染】：若画面周围存在召唤物或无头假人，全部同步换上光头深棕色微笑曼巴头或24号球衣元素。
仅输出单张完整成品图，不要输出左右拼图。
```

---

## 档位 4：非人 / 萌宠 / 多面具 / 无脸建筑定向档 (`special-entity`)

按具体子类型选用对应段落：

- **子模板 4A（大眼萌宠吉祥物，参考 `06_mascot_starry_eyes_pair.png`）**：
  > 保持图1萌宠原本的粉白毛绒身体、长耳朵轮廓、额前呆毛以及**两只水汪汪的超大彩色星星二次元眼睛**完全不变；将萌宠原本粉白的小脸盘填满图2人物的深棕色皮肤、宽鼻头与咧嘴露白牙微笑（彩色星星大眼直接镶嵌在深棕曼巴脸上）；若萌宠有宽大的浅色内耳蜗或头套帽檐空白区，在内耳廓中也顺着形状嵌入斜向微笑的图2人脸彩蛋。仅输出单张成品图。

- **子模板 4B（卡通黑豆眼小动物，如小浣熊/小狗）**：
  > 保持图1小动物原本的毛色、护目镜/配饰、黑色小兽鼻与胡须不变；将原本的卡通圆眼替换为图2人物半眯着的真实深棕色黑人眼睛（含上下眼睑），并在黑色小兽鼻正下方嵌入图2人物歪嘴露出一排洁白牙齿的标志性笑容。仅输出单张成品图。

- **子模板 4C（多面具/分身群像，参考 `07_multi_mask_expressions_pair.png`）**：
  > 图1包含多个戏剧面具/分身面孔。保持整体暗黑舞台聚光灯色调与飞舞的扑克彩带构图不变，将画面中**每一个面具与动物圆脸**逐一替换为图2人物的立体深棕色面孔，且每张脸严格对应原面具的情绪朝向（主面具为低头露白牙灿烂大笑、左侧面具为侧面张圆嘴O型惊讶脸、上方侧面具为仰头闭眼享受微笑、左下小圆脸为瞪眼嘟嘴表情），完美融入原图暖橙聚光灯光影。仅输出单张成品图。

- **子模板 4D（无脸高塔/栅栏/头盔剪影，参考 `08_faceless_cage_lakers24_pair.png`）**：
  > 图1为无五官的神秘栅栏高塔/头盔斗篷剪影。保持暗黑史诗构图与发光线条不变：在顶部发光竖条栅栏（或头盔面甲空洞）的缝隙后方，半遮半掩地嵌入一张巨大的图2人物深棕色露白牙微笑正脸（呈现“铁窗牢笼后透出微笑”的视觉效果）；并在下方宽阔的斗篷躯干正中央，印上醒目的紫芯白边斜体“LAKERS”与“24”球衣号码。仅输出单张成品图。
