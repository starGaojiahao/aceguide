#!/usr/bin/env python3
"""
将 3 个场景数据模块组装为标准 data/scenes.json。
"""

import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

from scenes_part1 import SCENES_PART_1
from scenes_part2 import SCENES_PART_2
from scenes_part3 import SCENES_PART_3


def main():
    all_scenes = SCENES_PART_1 + SCENES_PART_2 + SCENES_PART_3
    out_path = os.path.join(ROOT, "data", "scenes.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_scenes, f, ensure_ascii=False, indent=2)
    print(f"[OK] 已成功生成 {out_path}，共 {len(all_scenes)} 个 Ace Pro 旅游场景！")


if __name__ == "__main__":
    main()
