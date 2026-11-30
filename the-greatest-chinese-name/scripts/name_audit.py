#!/usr/bin/env python3
"""
name_audit.py — 候选名机械化预检（TheGreatestChineseName skill 配套脚本）

只做机械检查，不替代人工判断与官方查询：
  - 字数 / 重复字 / 多音字提醒 / 网红字预警 / 生僻复杂字提醒
  - 若安装了 pypinyin（pip3 install pypinyin），额外输出拼音与声调、三字同调检测

用法：
  python3 name_audit.py 林 知恒 晏清 沐宸
  python3 name_audit.py --file candidates.json   # [{"surname":"林","given":"知恒"}, ...]
输出：JSON
"""
import json
import os
import sys

# 支持 skill 自带的 vendor 依赖（pip3 install --target=scripts/vendor pypinyin）
_VENDOR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor")
if os.path.isdir(_VENDOR) and _VENDOR not in sys.path:
    sys.path.insert(0, _VENDOR)

# 名字中常见的多音字（非穷尽，命中即提醒人工定音）
POLYPHONIC = set("乐行重柏茜长数为说降泊朝曾差传弹当发分干冠好和会间见教结解禁卷"
                 "看空累量率脉蒙难宁漂铺强悄切曲圈任散丧扫色刹厦石熟属术似伺宿沓踏台陶"
                 "提调帖通拓莞万为蔚尉涡洗峡鲜相巷削叶邪殷饮应佣有予雨谕钥晕载扎咤择"
                 "轧症脂峙嘱筑拽琢兹钻")

# 网红/高频预警字（软提醒，非禁用；清单应结合公安年度姓名报告更新）
TRENDY = set("梓沐宸轩涵浩宇辰睿欣怡妍然子若曦瑶琳嘉浩然子轩芷晴梓萱一诺")

# 过度复杂、常见电子系统/日常书写不友好的字（硬提醒，最终以公安规范汉字查询为准）
VERY_COMPLEX = set("龘齉爩癵籱麣纞虋讟钃鸘麷鞻韽韾響顟饙騱饐騚")


def audit_one(surname: str, given: str) -> dict:
    full = surname + given
    warnings, redlines = [], []

    if not (2 <= len(full) <= 4):
        redlines.append(f"全名长度 {len(full)} 字，超出常规 2-4 字范围")
    if len(set(full)) != len(full):
        redlines.append("存在重复用字")

    poly = sorted({c for c in full if c in POLYPHONIC})
    if poly:
        warnings.append(f"含多音字 {poly}，需在报告中标注推荐读音")

    trendy = sorted({c for c in full if c in TRENDY})
    if trendy:
        warnings.append(f"含网红/高频字 {trendy}，注意时代性减分并结合重名查询判断")

    complex_ = sorted({c for c in full if c in VERY_COMPLEX})
    if complex_:
        redlines.append(f"含过度复杂字 {complex_}，落户/电子系统风险，需规范汉字查询确认")

    result = {"full_name": full, "redlines": redlines, "warnings": warnings}

    try:
        from pypinyin import pinyin, Style
        py = [p[0] for p in pinyin(full, style=Style.TONE3)]
        tones = []
        for token in py:
            for ch in token:
                if ch.isdigit():
                    tones.append(int(ch))
        result["pinyin"] = " ".join(py)
        result["tones"] = tones
        if len(tones) >= 3 and len(set(tones[:3])) == 1:
            warnings.append("前三字同声调，朗读缺少起伏")
        result["tone_check"] = "通过" if not any("同声调" in w for w in warnings) else "需调整"
    except ImportError:
        result["pinyin"] = None
        result["note"] = "未找到 pypinyin（含 scripts/vendor），跳过声调检查"

    result["pass_mechanical"] = not redlines
    return result


def main() -> None:
    args = sys.argv[1:]
    candidates = []
    if args and args[0] == "--file":
        with open(args[1], encoding="utf-8") as f:
            candidates = json.load(f)
    elif len(args) >= 2:
        surname, *givens = args
        candidates = [{"surname": surname, "given": g} for g in givens]
    else:
        print(__doc__)
        sys.exit(1)

    report = [audit_one(c["surname"], c["given"]) for c in candidates]
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
