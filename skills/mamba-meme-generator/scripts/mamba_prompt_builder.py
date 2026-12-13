#!/usr/bin/env python3
"""
Mamba Meme Prompt & Execution Builder (跨Agent通用牢图生图构建与执行脚本)
Zero third-party dependencies (uses Python 3 standard library only).

Features:
1. Resolves bundled Mamba universal reference asset (`mamba_base.png`) and mode-specific
   few-shot transformation cards (`few_shot_pairs/*_pair.png`).
2. Builds structured bilingual prompts enforcing the 6 visual laws of Mamba Memes.
3. Outputs ready-to-use JSON payload (prompt + reference image paths) for any host Agent's
   native image-generation tool, OR directly executes generation via `--execute` using:
   - `gemini-api` CLI (preferred if installed)
   - Gemini REST API (`GEMINI_API_KEY`)
   - OpenAI-compatible Image Edit API (`OPENAI_API_KEY`, optional `OPENAI_BASE_URL`)
4. Respects the plugin on/off switch (~/.mamba-meme/state.json, see mamba_toggle.py):
   refuses to run when switched off unless --force, and uses the stored default mode.
"""

from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
import shutil
import subprocess
import sys
import urllib.request
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mamba_toggle import load_state  # noqa: E402  (shared on/off switch state)

SKILL_ROOT = Path(__file__).resolve().parent.parent
RESOURCES_DIR = SKILL_ROOT / "resources"
PAIRS_DIR = RESOURCES_DIR / "few_shot_pairs"

MODE_PAIR_MAP = {
    "standard-blend": "01_standard_anime_blend_pair.png",
    "portrait-icetea": "02_portrait_hair_icetea_pair.png",
    "meme-contrast": "03_face_paste_contrast_pair.png",
    "heavy-athlete": "04_heavy_jersey_icetea_bball_pair.png",
    "full-mannequin": "05_full_athlete_mannequins_pair.png",
    "mascot-starry": "06_mascot_starry_eyes_pair.png",
    "multi-mask": "07_multi_mask_expressions_pair.png",
    "faceless-cage": "08_faceless_cage_lakers24_pair.png",
}


def build_prompt(
    mode: str,
    keep: str,
    skin_parts: str,
    props: str,
    lang: str = "zh",
    with_pair_card: bool = True,
) -> str:
    pair_clause_zh = (
        "（参考图3从左到右的原图->牢图融合尺度，但最终只输出单张改造后的成品图，严禁输出左右对比拼图）"
        if with_pair_card
        else ""
    )
    pair_clause_en = (
        " (follow the left-to-right transformation style in Image 3, outputting ONLY a single final image, NOT a side-by-side collage)"
        if with_pair_card
        else ""
    )

    if mode in ("standard-blend", "portrait-icetea"):
        if lang == "en":
            return (
                f"Transform Image 1 into an authentic Mamba Meme fusion using the facial bone structure, "
                f"rich dark-brown skin tone, and iconic white-teeth grin from Image 2{pair_clause_en}:\n"
                f"1. [STRICT PRESERVATION]: Keep 100% of Image 1's composition, background lighting, anime art style, "
                f"outfit, and especially {keep}. Front bangs must naturally overlap the forehead; do NOT make the character bald.\n"
                f"2. [MAMBA FACIAL FUSION]: Beneath the preserved hair bangs and eyes, seamlessly blend and repaint "
                f"a broad flat-bridged nose, pronounced smile lines, and a warm grin exposing a neat row of bright upper white teeth "
                f"matching Image 2 in Image 1's exact anime shading style.\n"
                f"3. [UNIFIED DARK SKIN]: Convert ALL exposed bare skin ({skin_parts}) into a uniform rich dark-brown skin tone.\n"
                f"4. [PROPS & CONTAGION]: {props or 'Keep background props consistent; if any secondary character or pet appears, apply the same dark-brown grinning face.'}\n"
                f"Output ONLY a single transformed image matching Image 1's exact aspect ratio."
            )
        return (
            f"以图1为基底进行标准高精“曼巴化（牢图）”改造，融合图2人物的面部骨相、深棕色肤色与标志性露白牙微笑{pair_clause_zh}：\n"
            f"1. 【严格保留项】：100%保留图1原本的画面构图、背景光影、绘画笔触风格、服装款式，尤其必须完整保留：{keep}。前刘海必须自然压在额头上方，严禁剃成光头。\n"
            f"2. 【曼巴五官融合】：在保留的刘海与眼睛下方，将眉骨、宽阔立体的黑人鼻翼与鼻头、明显法令纹、咧嘴露出一排洁白整齐上排牙齿的微笑与圆润下巴，无缝重绘融合为图2人物的神韵，画风与图1完全统一。\n"
            f"3. 【全身裸露皮肤同步黑皮化】：将所有暴露在衣物外的裸露皮肤（{skin_parts}）统一重绘为与脸部一致的深棕色黑人肤色，保留高光与立体阴影。\n"
            f"4. 【梗道具与无死角传染】：{props or '若画面中有手持饮品可替换为黄橙色瓶装康师傅冰红茶；若有副角色、宠物或画中画角色，同步改造成深棕露齿笑脸。'}\n"
            f"注意：最终仅输出与图1宽高比完全一致的单张完整成品图，不要输出左右拼图。"
        )

    if mode == "meme-contrast":
        return (
            f"将图1改造成经典“白身黑脸贴图反差风”牢图表情包，参考图2人物的写实五官与灿烂露白牙笑容{pair_clause_zh}：\n"
            f"1. 【白身黑脸反差】：完全保留图1的服装以及身体四肢原本的白皙二次元肤色不变；严格保留原有的：{keep}。\n"
            f"2. 【刘海下无缝嵌真脸】：在原有前刘海遮挡层下方，按头部透视角度无缝嵌入图2人物完整的深棕色写实正脸（含写实眉眼、宽鼻头与露上排白牙笑容）。\n"
            f"3. 【道具与背景增强】：{props or '保持原背景，若有手持杯子可替换为康师傅冰红茶瓶子。'}\n"
            f"仅输出单张完整成品图，不要输出对比拼图。"
        )

    if mode in ("heavy-athlete", "full-mannequin"):
        return (
            f"将图1改造成“重度曼巴篮球运动员套装版”牢图，深度融合图2的湖人24号球衣与人物特征{pair_clause_zh}：\n"
            f"1. 【动作与头部】：严格保持图1的全身动态姿势不变；头部保留：{keep}，面部重绘为图2深棕色皮肤、宽鼻翼与露上排白牙微笑，四肢肌肉与裸露皮肤（{skin_parts}）全部改为深棕色（右大臂带皇冠纹身）。\n"
            f"2. 【湖人24号紫金球衣】：将服装替换为图2同款洛杉矶湖人队主场明黄色紫边V领篮球球衣与球裤，胸前印有紫芯白边斜体“LAKERS”与“24”号。\n"
            f"3. 【梗道具与背景】：{props or '手持武器或饮品替换为黄橙色康师傅冰红茶（或冰红茶巨剑），空手抓一颗斯伯丁篮球；周围无头人偶或副角色全部长出光头深棕微笑曼巴头。'}\n"
            f"仅输出单张完整成品图，不要输出左右拼图。"
        )

    # special-entity modes: mascot-starry, multi-mask, faceless-cage
    return (
        f"将图1的特殊形态主体按“非人/群像/建筑牢图法则”进行曼巴化改造，参考图2人物的深棕肤色、宽鼻头与露白牙微笑{pair_clause_zh}：\n"
        f"1. 【结构锚点保留】：保留图1的核心轮廓与特征：{keep}。\n"
        f"2. 【定向映射与无死角传染】：{props or '若为大眼萌宠则保留彩色星星大眼并将脸盘填满深棕宽鼻露白牙笑；若为多面具群像则将每张面具替换为对应情绪的图2表情脸；若为无脸栅栏/头盔则在缝隙后透出微笑曼巴大脸并在胸口印紫白LAKERS 24。'}\n"
        f"仅输出单张完整成品图，不要输出左右拼图。"
    )


def _model_env(name: str, default: str) -> str:
    return os.environ.get(name) or default


def execute_gemini_cli(prompt: str, images: list[Path], out_path: Path, model: str) -> str:
    cli = shutil.which("gemini-api")
    if not cli:
        raise RuntimeError("gemini-api CLI not found in PATH")
    cmd = [cli, "image", prompt, "-m", model, "--out", str(out_path)]
    for img in images:
        cmd.extend(["-i", str(img)])
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"gemini-api failed ({proc.returncode}): {proc.stderr.strip()}")
    return proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else str(out_path)


def execute_gemini_rest(prompt: str, images: list[Path], out_path: Path, api_key: str, model: str) -> str:
    parts: list[dict] = []
    for img in images:
        mime, _ = mimetypes.guess_type(str(img))
        parts.append({"inline_data": {"mime_type": mime or "image/png",
                                      "data": base64.b64encode(img.read_bytes()).decode("ascii")}})
    parts.append({"text": prompt})
    payload = {"contents": [{"parts": parts}],
               "generationConfig": {"responseModalities": ["TEXT", "IMAGE"]}}
    base = _model_env("GEMINI_BASE_URL", "https://generativelanguage.googleapis.com/v1beta")
    req = urllib.request.Request(
        f"{base.rstrip('/')}/models/{model}:generateContent",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=300) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    for cand in data.get("candidates", []):
        for part in cand.get("content", {}).get("parts", []):
            inline = part.get("inlineData") or part.get("inline_data")
            if inline and inline.get("data"):
                out_path.parent.mkdir(parents=True, exist_ok=True)
                out_path.write_bytes(base64.b64decode(inline["data"]))
                return str(out_path)
    raise RuntimeError(f"No image returned from Gemini REST API: {json.dumps(data, ensure_ascii=False)[:400]}")


def execute_openai(prompt: str, images: list[Path], out_path: Path, api_key: str, model: str) -> str:
    """OpenAI-compatible /images/edits with multiple reference images (gpt-image-1 style)."""
    boundary = f"----mamba{uuid.uuid4().hex}"
    body = bytearray()

    def field(name: str, value: str) -> None:
        body.extend(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{name}\"\r\n\r\n{value}\r\n".encode("utf-8"))

    field("model", model)
    field("prompt", prompt)
    for img in images:
        mime, _ = mimetypes.guess_type(str(img))
        body.extend(
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"image[]\"; filename=\"{img.name}\"\r\n"
            f"Content-Type: {mime or 'image/png'}\r\n\r\n".encode("utf-8")
        )
        body.extend(img.read_bytes())
        body.extend(b"\r\n")
    body.extend(f"--{boundary}--\r\n".encode("utf-8"))

    base = _model_env("OPENAI_BASE_URL", "https://api.openai.com/v1")
    req = urllib.request.Request(
        f"{base.rstrip('/')}/images/edits",
        data=bytes(body),
        headers={"Authorization": f"Bearer {api_key}",
                 "Content-Type": f"multipart/form-data; boundary={boundary}"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=300) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    for item in data.get("data", []):
        if item.get("b64_json"):
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_bytes(base64.b64decode(item["b64_json"]))
            return str(out_path)
        if item.get("url"):
            with urllib.request.urlopen(item["url"], timeout=120) as img_resp:
                out_path.parent.mkdir(parents=True, exist_ok=True)
                out_path.write_bytes(img_resp.read())
            return str(out_path)
    raise RuntimeError(f"No image returned from OpenAI-compatible API: {json.dumps(data, ensure_ascii=False)[:400]}")


def pick_backend(requested: str) -> str:
    if requested != "auto":
        return requested
    if shutil.which("gemini-api"):
        return "gemini-cli"
    if os.environ.get("GEMINI_API_KEY"):
        return "gemini-rest"
    if os.environ.get("OPENAI_API_KEY"):
        return "openai"
    return "none"


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass

    state = load_state()
    parser = argparse.ArgumentParser(description="Build or execute Mamba Meme (牢图) image generation.")
    parser.add_argument("--input", "-i", required=True, help="Path to user input original image")
    parser.add_argument("--mode", "-m", choices=list(MODE_PAIR_MAP.keys()), default=None,
                        help=f"Transformation preset (default: from switch state, currently {state['default_mode']})")
    parser.add_argument("--keep", default="原有发型、前刘海每一缕发丝遮挡层级、头饰与二次元发光彩色大眼睛",
                        help="Features from Input Image 1 that must be strictly preserved")
    parser.add_argument("--skin-parts", default="脸部、脖子、锁骨、裸露的手臂与手掌、裸露的腿部皮肤",
                        help="Exposed bare skin regions to synchronize to rich dark-brown tone")
    parser.add_argument("--props", default="",
                        help="Prop replacements (Master Kong Ice Red Tea, basketball, LAKERS 24) & background contagion")
    parser.add_argument("--lang", choices=["zh", "en"], default="zh", help="Prompt language")
    parser.add_argument("--no-pair-card", action="store_true", help="Omit Image 3 few-shot side-by-side card")
    parser.add_argument("--execute", action="store_true", help="Generate the image directly via a backend")
    parser.add_argument("--backend", choices=["auto", "gemini-cli", "gemini-rest", "openai"], default="auto",
                        help="auto = gemini-api CLI > GEMINI_API_KEY > OPENAI_API_KEY")
    parser.add_argument("--model", default=None,
                        help="Override model id (defaults: gemini-cli=gemini-nano-banana-2.1, "
                             "gemini-rest=$MAMBA_GEMINI_MODEL or gemini-3-pro-image, openai=$MAMBA_OPENAI_MODEL or gpt-image-1)")
    parser.add_argument("--out", "-o", default="./mamba_output.png", help="Output image path when --execute is set")
    parser.add_argument("--force", action="store_true", help="Run even if the plugin switch is off")
    args = parser.parse_args()

    if state["status"] == "off" and not args.force:
        print(json.dumps({"error": "牢图插件已关闭（/mamba on 开启，或加 --force 强制执行）",
                          "switch": state}, ensure_ascii=False, indent=2), file=sys.stderr)
        return 4

    mode = args.mode or state["default_mode"]
    input_path = Path(args.input).expanduser().resolve()
    if not input_path.exists():
        print(json.dumps({"error": f"Input image not found: {input_path}"}, ensure_ascii=False), file=sys.stderr)
        return 2

    mamba_base = RESOURCES_DIR / "mamba_base.png"
    if not mamba_base.exists():
        mamba_base = RESOURCES_DIR / "mamba_base.webp"
    pair_card = PAIRS_DIR / MODE_PAIR_MAP[mode]
    use_pair = (not args.no_pair_card) and pair_card.exists()
    ref_images = [input_path, mamba_base] + ([pair_card] if use_pair else [])

    prompt = build_prompt(mode=mode, keep=args.keep, skin_parts=args.skin_parts, props=args.props,
                          lang=args.lang, with_pair_card=use_pair)

    result: dict = {
        "switch_status": state["status"],
        "mode": mode,
        "reference_images": [str(p) for p in ref_images],
        "image_roles": {
            "image_1_target_original": str(input_path),
            "image_2_mamba_base_asset": str(mamba_base),
            **({"image_3_few_shot_transformation_pair": str(pair_card)} if use_pair else {}),
        },
        "prompt": prompt,
    }

    if args.execute:
        backend = pick_backend(args.backend)
        out_path = Path(args.out).expanduser().resolve()
        try:
            if backend == "gemini-cli":
                saved = execute_gemini_cli(prompt, ref_images, out_path, args.model or "gemini-nano-banana-2.1")
            elif backend == "gemini-rest":
                key = os.environ.get("GEMINI_API_KEY")
                if not key:
                    raise RuntimeError("GEMINI_API_KEY is not set")
                saved = execute_gemini_rest(prompt, ref_images, out_path, key,
                                            args.model or _model_env("MAMBA_GEMINI_MODEL", "gemini-3-pro-image"))
            elif backend == "openai":
                key = os.environ.get("OPENAI_API_KEY")
                if not key:
                    raise RuntimeError("OPENAI_API_KEY is not set")
                saved = execute_openai(prompt, ref_images, out_path, key,
                                       args.model or _model_env("MAMBA_OPENAI_MODEL", "gpt-image-1"))
            else:
                print(json.dumps({"error": "未找到可用生图后端：请安装 gemini-api CLI，或设置 GEMINI_API_KEY / "
                                           "OPENAI_API_KEY；也可以去掉 --execute，把 prompt 与 reference_images "
                                           "交给宿主 Agent 自带的生图工具。", **result},
                                 ensure_ascii=False, indent=2), file=sys.stderr)
                return 3
        except Exception as exc:  # noqa: BLE001 - surface any backend failure to the calling agent
            print(json.dumps({"error": f"{backend} 生图失败：{exc}", **result}, ensure_ascii=False, indent=2),
                  file=sys.stderr)
            return 1
        result["executed_via"] = backend
        result["output_path"] = saved

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
