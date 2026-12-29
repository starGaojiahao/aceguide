#!/usr/bin/env python3
"""
AceGuide 数据规范与 Insta360 Ace Pro（一代）硬件约束自动化校验脚本。
运行方式：python3 scripts/validate_data.py [--skip-images]
"""

import json
import os
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONSTRAINTS_PATH = os.path.join(ROOT, "data", "camera_constraints.json")
SCENES_PATH = os.path.join(ROOT, "data", "scenes.json")
GLOSSARY_PATH = os.path.join(ROOT, "data", "glossary.json")


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def validate_scene(scene, idx, constraints, skip_images=False):
    errors = []
    sid = scene.get("id", f"<index:{idx}>")
    prefix = f"[{sid}]"

    required_top = [
        "id",
        "title",
        "subtitle",
        "mediaType",
        "category",
        "lighting",
        "difficulty",
        "aliases",
        "quickParams",
        "advancedParams",
        "paramReasons",
        "menuSteps",
        "pitfalls",
        "framing",
        "image",
    ]
    for field in required_top:
        if field not in scene:
            errors.append(f"{prefix} 缺少必填字段: {field}")

    if errors:
        return errors

    mtype = scene["mediaType"]
    if mtype not in constraints["validMediaTypes"]:
        errors.append(f"{prefix} 非法 mediaType: {mtype}")

    if scene["category"] not in constraints["validCategories"]:
        errors.append(f"{prefix} 非法 category: {scene['category']}")

    if scene["lighting"] not in constraints["validLightings"]:
        errors.append(f"{prefix} 非法 lighting: {scene['lighting']}")

    if not isinstance(scene["aliases"], list) or len(scene["aliases"]) < 3:
        errors.append(f"{prefix} aliases 至少需要 3 个搜索关键词")

    qp = scene["quickParams"]
    ap = scene["advancedParams"]

    mode = qp.get("mode")
    valid_modes = constraints["validModes"].get(mtype, [])
    if mode not in valid_modes:
        errors.append(f"{prefix} 模式 '{mode}' 与 mediaType '{mtype}' 不匹配（允许: {valid_modes}）")

    res = qp.get("resolution")
    valid_res = constraints["validResolutions"].get(mtype, [])
    if res not in valid_res:
        errors.append(f"{prefix} 分辨率 '{res}' 非法（允许: {valid_res}）")

    fps = qp.get("fps")
    if mtype != "photo":
        allowed_fps = constraints["validFpsByMode"].get(mode, [])
        if fps not in allowed_fps:
            errors.append(f"{prefix} Ace Pro 一代模式 '{mode}' 不支持帧率 {fps}（允许: {allowed_fps}）")
        if res == "8K" and isinstance(fps, int) and fps > constraints["rules"]["eightKMaxFpsAcePro1"]:
            errors.append(f"{prefix} Ace Pro 一代 8K 最高仅支持 24fps，当前为 {fps}")
    else:
        if fps is not None:
            errors.append(f"{prefix} 照片模式 fps 应为 null，当前为 {fps}")

    ar = qp.get("aspectRatio")
    if ar not in constraints["validAspectRatios"]:
        errors.append(f"{prefix} 非法画幅比例: {ar}")

    fov = qp.get("fov")
    if fov not in constraints["validFovs"]:
        errors.append(f"{prefix} 非法 FOV 视角: {fov}")

    stab = qp.get("stabilization")
    if stab not in constraints["validStabilizations"]:
        errors.append(f"{prefix} 非法防抖设置: {stab}")

    # 硬件互斥与一代 Ace Pro 硬约束
    active_hdr = bool(ap.get("activeHdr", False))
    if active_hdr:
        if mode != "普通录像":
            errors.append(f"{prefix} Active HDR 仅在普通录像模式生效，当前模式为 '{mode}'")
        if isinstance(fps, int) and fps > constraints["rules"]["activeHdrMaxFpsAcePro1"]:
            errors.append(f"{prefix} Ace Pro 一代 Active HDR 仅在 ≤30fps 时生效，当前为 {fps}fps")
        if res in constraints["rules"]["activeHdrDisallowedResolutions"]:
            errors.append(f"{prefix} Ace Pro 一代 {res} 分辨率不支持 Active HDR")

    if mode == "纯净夜景 (PureVideo)":
        if isinstance(fps, int) and fps > constraints["rules"]["pureVideoMaxFpsAcePro1"]:
            errors.append(f"{prefix} Ace Pro 一代纯净夜景最高 30fps，当前为 {fps}")
        if active_hdr:
            errors.append(f"{prefix} 纯净夜景模式不能同时开启 Active HDR")

    if mode == "自由比例录像 (FreeFrame)":
        if ar != constraints["rules"]["freeFrameRequiredAspectRatio"]:
            errors.append(f"{prefix} 自由比例录像画幅必须为 4:3，当前为 {ar}")
        if isinstance(fps, int) and fps > constraints["rules"]["freeFrameMaxFps"]:
            errors.append(f"{prefix} 自由比例录像最高 60fps，当前为 {fps}")

    if mode == "慢动作":
        if not isinstance(fps, int) or fps < constraints["rules"]["slowMoMinFps"]:
            errors.append(f"{prefix} 慢动作模式帧率必须 ≥100fps，当前为 {fps}")

    # 进阶参数白名单
    if ap.get("colorProfile") not in constraints["validColorProfiles"]:
        errors.append(f"{prefix} 非法 colorProfile: {ap.get('colorProfile')}")
    if ap.get("sharpness") not in constraints["validSharpness"]:
        errors.append(f"{prefix} 非法 sharpness: {ap.get('sharpness')}")
    if ap.get("audio") not in constraints["validAudioModes"]:
        errors.append(f"{prefix} 非法 audio: {ap.get('audio')}")
    if ap.get("exposurePreset") not in constraints["validExposurePresets"]:
        errors.append(f"{prefix} 非法 exposurePreset: {ap.get('exposurePreset')}")

    # 真机手势步骤校验
    steps = scene["menuSteps"]
    if not isinstance(steps, list) or len(steps) < 3:
        errors.append(f"{prefix} menuSteps 至少需要 3 步操作指引")
    else:
        for s_idx, step in enumerate(steps):
            g = step.get("gesture")
            if g not in constraints["validGestures"]:
                errors.append(f"{prefix} menuSteps[{s_idx}] 非法手势类型: {g}")
            if not step.get("label") or not step.get("action"):
                errors.append(f"{prefix} menuSteps[{s_idx}] 缺少 label 或 action")

    if not isinstance(scene["pitfalls"], list) or len(scene["pitfalls"]) < 1:
        errors.append(f"{prefix} pitfalls 至少需要 1 条避坑提示")

    # 取景指导校验
    framing = scene["framing"]
    if framing.get("overlayDefault") not in constraints["validOverlays"]:
        errors.append(f"{prefix} framing.overlayDefault 非法: {framing.get('overlayDefault')}")
    if framing.get("positionType") not in constraints["validPositions"]:
        errors.append(f"{prefix} framing.positionType 非法: {framing.get('positionType')}")
    if not framing.get("tips") or len(framing["tips"]) < 2:
        errors.append(f"{prefix} framing.tips 至少需要 2 条取景技巧")
    if not framing.get("movementSteps") or len(framing["movementSteps"]) < 2:
        errors.append(f"{prefix} framing.movementSteps 至少需要 2 条拍摄动作步骤")

    # 图片检查
    img_path = scene["image"].get("localPath", "")
    if not img_path:
        errors.append(f"{prefix} image.localPath 不能为空")
    elif not skip_images:
        full_img = os.path.join(ROOT, img_path.replace("/", os.sep))
        if not os.path.isfile(full_img) or os.path.getsize(full_img) < 1024:
            errors.append(f"{prefix} 本地图片缺失或文件异常: {img_path}")

    return errors


def main():
    skip_images = "--skip-images" in sys.argv
    if not os.path.isfile(CONSTRAINTS_PATH):
        print("ERROR: 找不到 data/camera_constraints.json")
        sys.exit(1)

    constraints = load_json(CONSTRAINTS_PATH)
    print(f"[OK] 已加载相机约束配置: {constraints['cameraModel']} (第 {constraints['generation']} 代)")

    total_errors = []

    if os.path.isfile(SCENES_PATH):
        scenes = load_json(SCENES_PATH)
        seen_ids = set()
        cat_counter = Counter()
        type_counter = Counter()
        light_counter = Counter()

        for i, sc in enumerate(scenes):
            sid = sc.get("id")
            if sid in seen_ids:
                total_errors.append(f"重复的场景 ID: {sid}")
            seen_ids.add(sid)
            total_errors.extend(validate_scene(sc, i, constraints, skip_images=skip_images))
            cat_counter[sc.get("category", "?")] += 1
            type_counter[sc.get("mediaType", "?")] += 1
            light_counter[sc.get("lighting", "?")] += 1

        print(f"[INFO] 场景总数: {len(scenes)}")
        print("[INFO] 分类分布:", dict(cat_counter))
        print("[INFO] 媒介分布:", dict(type_counter))
        print("[INFO] 光线分布:", dict(light_counter))
    else:
        print("[WARN] data/scenes.json 尚未创建（如处于 M1 阶段属正常情况）")

    if os.path.isfile(GLOSSARY_PATH):
        glossary = load_json(GLOSSARY_PATH)
        for key in ["gestures", "terms", "checklist", "bitrates"]:
            if key not in glossary:
                total_errors.append(f"glossary.json 缺少键: {key}")
        print(f"[INFO] 百科词条数: {len(glossary.get('terms', []))}")
    else:
        print("[WARN] data/glossary.json 尚未创建")

    if total_errors:
        print(f"\n[FAIL] 发现 {len(total_errors)} 处错误:")
        for e in total_errors[:50]:
            print("  -", e)
        if len(total_errors) > 50:
            print(f"  ... 以及另外 {len(total_errors) - 50} 处错误")
        sys.exit(1)

    print("\n[PASS] 所有 Ace Pro 一代硬件参数约束与数据校验全部通过！")


if __name__ == "__main__":
    main()
