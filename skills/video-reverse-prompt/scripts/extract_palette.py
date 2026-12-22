#!/usr/bin/env python3
"""从参考图中提取主色板、点睛色、冷暖关系与明度/对比度/饱和度数据，供画风拆解与提示词反推使用。

用法：
  python extract_palette.py image1.jpg [image2.png ...] --k 6
  python extract_palette.py image1.jpg --k 6 --json
"""

from __future__ import annotations

import argparse
import colorsys
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def load_pixels(path: Path, max_side: int = 256) -> np.ndarray:
    img = Image.open(path).convert("RGB")
    img.thumbnail((max_side, max_side))
    return np.asarray(img, dtype=float).reshape(-1, 3)


def kmeans(x: np.ndarray, k: int, iters: int = 40, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    k = max(1, min(k, len(x)))
    rng = np.random.default_rng(seed)
    centers = [x[rng.integers(len(x))]]
    for _ in range(1, k):
        d = np.min(((x[:, None, :] - np.array(centers)[None]) ** 2).sum(-1), axis=1)
        total = d.sum()
        if total <= 0:
            centers.append(x[rng.integers(len(x))])
        else:
            centers.append(x[rng.choice(len(x), p=d / total)])
    centers_arr = np.array(centers, dtype=float)
    labels = np.zeros(len(x), dtype=int)
    for _ in range(iters):
        labels = np.argmin(((x[:, None, :] - centers_arr[None]) ** 2).sum(-1), axis=1)
        new_centers = np.array(
            [x[labels == i].mean(0) if np.any(labels == i) else centers_arr[i] for i in range(k)],
            dtype=float,
        )
        if np.allclose(new_centers, centers_arr, atol=0.5):
            centers_arr = new_centers
            break
        centers_arr = new_centers
    return centers_arr, labels


def rgb_to_hex(rgb: np.ndarray) -> str:
    r, g, b = (int(np.clip(round(v), 0, 255)) for v in rgb)
    return f"#{r:02X}{g:02X}{b:02X}"


def describe_rgb(rgb: np.ndarray) -> tuple[str, str, float, float]:
    r, g, b = (float(np.clip(v, 0, 255)) / 255.0 for v in rgb)
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    hue_deg = h * 360.0

    if s < 0.08:
        if v < 0.2:
            color_name = "深炭黑"
        elif v < 0.45:
            color_name = "深灰"
        elif v < 0.78:
            color_name = "中性灰"
        else:
            color_name = "冷白/象牙白"
        temp = "中性"
    else:
        if hue_deg < 18 or hue_deg >= 342:
            color_name, temp = "红", "暖"
        elif hue_deg < 42:
            color_name, temp = "橙/琥珀", "暖"
        elif hue_deg < 68:
            color_name, temp = "黄/金", "暖"
        elif hue_deg < 160:
            color_name, temp = "绿", "偏冷"
        elif hue_deg < 200:
            color_name, temp = "青/碧", "冷"
        elif hue_deg < 255:
            color_name, temp = "蓝", "冷"
        elif hue_deg < 295:
            color_name, temp = "紫", "偏冷"
        else:
            color_name, temp = "品红/玫红", "偏暖"

        prefix = ""
        if v < 0.3:
            prefix = "深暗"
        elif v > 0.8 and s < 0.35:
            prefix = "浅淡"
        elif s < 0.3:
            prefix = "灰调"
        elif s > 0.7:
            prefix = "高饱和"
        color_name = f"{prefix}{color_name}"

    return color_name, temp, s, v


def analyze_pixels(pixels: np.ndarray, k: int) -> dict:
    centers, labels = kmeans(pixels, k)
    counts = np.bincount(labels, minlength=len(centers))
    order = np.argsort(-counts)

    palette = []
    for idx in order:
        ratio = float(counts[idx]) / float(len(pixels))
        if ratio <= 0:
            continue
        rgb = centers[idx]
        name, temp, sat, val = describe_rgb(rgb)
        palette.append(
            {
                "hex": rgb_to_hex(rgb),
                "ratio_pct": round(ratio * 100.0, 1),
                "describe": name,
                "temperature": temp,
                "saturation": round(sat, 3),
                "value": round(val, 3),
            }
        )

    # Pixel-level brightness (Rec.709 luma) and HSV saturation
    norm = np.clip(pixels / 255.0, 0.0, 1.0)
    luma = 0.2126 * norm[:, 0] + 0.7152 * norm[:, 1] + 0.0722 * norm[:, 2]
    max_c = norm.max(axis=1)
    min_c = norm.min(axis=1)
    sat_arr = np.where(max_c > 0, (max_c - min_c) / np.where(max_c > 0, max_c, 1.0), 0.0)

    mean_sat = float(sat_arr.mean())
    accents = [
        item for item in palette if item["ratio_pct"] < 8.0 and item["saturation"] > mean_sat + 0.2
    ]

    p80, p20 = np.percentile(luma, [80, 20])
    hi_pixels = pixels[luma >= p80]
    lo_pixels = pixels[luma <= p20]
    hi_rgb = hi_pixels.mean(axis=0) if len(hi_pixels) else pixels.mean(axis=0)
    lo_rgb = lo_pixels.mean(axis=0) if len(lo_pixels) else pixels.mean(axis=0)
    hi_desc, hi_temp, _, _ = describe_rgb(hi_rgb)
    lo_desc, lo_temp, _, _ = describe_rgb(lo_rgb)

    med_luma = float(np.median(luma))
    tone = "高调" if med_luma > 0.6 else ("低调" if med_luma < 0.35 else "中调")
    std_luma = float(luma.std())
    contrast = "强对比" if std_luma > 0.25 else ("偏平/低对比" if std_luma < 0.15 else "中等对比")
    sat_level = "高饱和" if mean_sat > 0.6 else ("低饱和" if mean_sat < 0.3 else "中等饱和")

    return {
        "palette": palette,
        "accents": accents,
        "highlight": {"hex": rgb_to_hex(hi_rgb), "describe": hi_desc, "temperature": hi_temp},
        "shadow": {"hex": rgb_to_hex(lo_rgb), "describe": lo_desc, "temperature": lo_temp},
        "stats": {
            "median_luma": round(med_luma, 3),
            "tone": tone,
            "dark_ratio_pct": round(float((luma < 0.2).mean() * 100.0), 1),
            "bright_ratio_pct": round(float((luma > 0.8).mean() * 100.0), 1),
            "luma_std": round(std_luma, 3),
            "contrast": contrast,
            "mean_saturation": round(mean_sat, 3),
            "saturation_level": sat_level,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="从参考图提取主色板、冷暖与影调数据（K-means）")
    parser.add_argument("images", nargs="+", type=Path, help="参考图片路径（支持多张）")
    parser.add_argument("--k", type=int, default=6, help="聚类主色数量，默认 6")
    parser.add_argument("--json", action="store_true", dest="as_json", help="输出 JSON 格式")
    args = parser.parse_args()

    loaded: list[tuple[Path, np.ndarray]] = []
    for img_path in args.images:
        try:
            loaded.append((img_path, load_pixels(img_path)))
        except Exception as exc:
            print(f"[跳过] 无法读取图片 {img_path}: {exc}", file=sys.stderr)

    if not loaded:
        print("没有可读取的图片", file=sys.stderr)
        return 1

    merged = np.vstack([px for _, px in loaded])
    result = analyze_pixels(merged, args.k)

    per_image = []
    if len(loaded) > 1:
        for img_path, px in loaded:
            sub = analyze_pixels(px, min(3, args.k))
            per_image.append({"image": str(img_path), "top3": sub["palette"][:3]})
        result["per_image"] = per_image

    if args.as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    print("== 主色 ==")
    for p in result["palette"]:
        print(f"  {p['hex']}  {p['ratio_pct']:5.1f}%  {p['describe']}（{p['temperature']}）")

    print("\n== 点睛色候选 ==")
    if result["accents"]:
        for a in result["accents"]:
            print(f"  {a['hex']}  {a['ratio_pct']:5.1f}%  {a['describe']}（饱和度 {a['saturation']}）")
    else:
        print("  无明显点睛色")

    hi, lo = result["highlight"], result["shadow"]
    print("\n== 冷暖关系 ==")
    print(f"  亮部（Top 20%）：{hi['hex']} {hi['describe']}（{hi['temperature']}）")
    print(f"  暗部（Bottom 20%）：{lo['hex']} {lo['describe']}（{lo['temperature']}）")

    st = result["stats"]
    print("\n== 明度与饱和 ==")
    print(f"  明度中位数：{st['median_luma']}（{st['tone']}） | 暗部占比：{st['dark_ratio_pct']}% | 亮部占比：{st['bright_ratio_pct']}%")
    print(f"  对比度（明度标准差）：{st['luma_std']}（{st['contrast']}）")
    print(f"  整体饱和度：{st['mean_saturation']}（{st['saturation_level']}）")

    if per_image:
        print("\n== 各图前 3 主色（检查参考图是否同一种风格）==")
        for item in per_image:
            cols = ", ".join(f"{c['hex']}({c['ratio_pct']}%)" for c in item["top3"])
            print(f"  {Path(item['image']).name}: {cols}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
