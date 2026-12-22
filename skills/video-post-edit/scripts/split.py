#!/usr/bin/env python3
"""分屏、多格对比、画中画：每一格放它自己那条素材里的一个窗口。窗口比例跟格子一样、中心对准主体，格子变窄时窗口
跟着变窄，主体一直留在格子里；入场、推开、过冲回弹都是格子位置的关键帧。

    python3 skills/edit-composition-project-handbook/examples/split.py work/split.json work/split.mp4
    python3 skills/edit-composition-project-handbook/examples/split.py work/split.json --plan     # 只打印每格的窗口(和分隔线位置)，不出片

不要把素材铺满全屏、再拿一条分隔线当遮罩扫过去：那样每格露出的是素材的左半边或右半边，主体在中间就被切掉了
(那是擦除转场，用户点名要擦除时才这样做)。

split.json(注释里的写法照抄时去掉注释)：
{
  "size": [960, 720], "fps": 24, "duration": 6.1,
  "background": "#000000",                    // 格子没盖住的地方
  "cells": [                                   // 后写的盖在先写的上面
    {"src": "src/a.mp4",
     "start": 0,                               // 从素材第几秒开始用；素材播完停在最后一帧
     "from": 0,                                // 成片第几秒开始播它(之前停在 start 那一帧)
     "anchor": [0.5, 0.45],                    // 窗口中心 = 这一格要保住的主体在素材画面里的位置(0~1，左上是 0,0)；
                                               // 主体会走动就写关键帧 [[成片秒, x, y], ...]；
                                               // 也可以写 {"reframe": "work/reframe.json"}：用 reframe 跟着人算出的取景中心
     "fit": "cover",                           // cover：裁掉多的(实拍)；contain：整张放进格子，空处垫同一画面的模糊放大
                                               // (录屏、幻灯片、带字的图)
     "rect": [[0, 0, 0, 960, 720],             // 格子位置 [成片秒, x, y, 宽, 高](像素，可以在画面外)，关键帧之间缓动；
              [1.4, 0, 0, 960, 720],           // 第 6 项是到这一帧的缓动：linear / in / out / inout(缺省)
              [1.6, 0, 0, 461, 720, "out"],    // 过冲回弹：多写一个越过终点的关键帧，再回到终点
              [1.7, 0, 0, 480, 720]],
     "vf": "eq=saturation=0.85:brightness=-0.08:enable='gte(t,1.7)'",  // 可选：解码时先加的 ffmpeg 滤镜(t 从 start 那一刻算起)
     "border": [4, "#ffffff"]                  // 可选：格子描边 [像素, 颜色]；"radius": 24 圆角(画中画)
    },
    {"src": "src/b.mp4", "start": 0.3, "from": 1.4, "anchor": [0.5, 0.5],
     "rect": [[1.4, 960, 0, 480, 720], [1.6, 461, 0, 499, 720, "out"], [1.7, 480, 0, 480, 720]]}
  ]
}

两格左右(或上下)分屏、中间一条分隔线(可以推开、回弹、从画面外移进来)时，顶层写 divider，格子不写 rect：
{
  "size": [960, 720], "fps": 24, "duration": 6.1,
  "divider": {"axis": "x",                     // x：竖线，左右两格；y：横线，上下两格
              "keys": [[0, 960], [1.4, 960], [1.6, 461, "out"], [1.7, 480]]},  // [成片秒, 分隔线位置(像素), 缓动?]
  "cells": [{"src": "src/a.mp4", "anchor": [0.5, 0.45]},        // 第一格：分隔线左边(axis y 时上边)
            {"src": "src/b.mp4", "start": 0.3, "from": 1.4}]     // 第二格：分隔线右边(下边)
}
每一帧两格的边都正好落在分隔线上(按整像素算，不会露出底色或互相压住)，另一边贴着画面边。分隔线写到画面外
(大于宽度或小于 0)，那一格就整个在画面外，移进来时从一条缝开始变宽；想让它保持宽度整块滑进来，给那一格加
"span": 480(这一格至少这么宽，滑到位后照样贴着画面边，回弹时不会露底)。anchor、fit、vf、start、from、border 照旧；
divider 和格子的 rect 只能二选一，divider 只配两格。

主体位置：人可以先跑 `reframe --input <素材> --output x.mp4 --aspect <格子宽:高> --no-render --plan-out work/a.reframe.json`，
anchor 写 {"reframe": "work/a.reframe.json"}(取景框中心就是人，时间按 start/from 换算好)；产品、文字、动作发生的位置
用 look 看过后自己给。--plan 会标出窗口被素材边缘挡住、主体偏到格子边上
的时刻。只出画面(无声)，声音另外做、最后合并。出完用 look 在入场完成后和片尾各看一帧，确认每格的主体都在。
"""
import json
import math
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

from PIL import Image, ImageDraw, ImageFilter

EASE = {
    "linear": lambda u: u,
    "in": lambda u: u ** 3,
    "out": lambda u: 1 - (1 - u) ** 3,
    "inout": lambda u: 4 * u ** 3 if u < 0.5 else 1 - (-2 * u + 2) ** 3 / 2,
}


def keyframes(v, width):
    """[a, b, ...] 或 [[t, a, b, ...(, ease)], ...] → 按时间排好的 [(t, (a, b, ...), ease)]。"""
    if isinstance(v, (int, float)):
        v = [v]
    if v and not isinstance(v[0], (list, tuple)):
        return [(0.0, tuple(float(x) for x in v[:width]), "linear")]
    out = []
    for k in v:
        ease = k[width + 1] if len(k) > width + 1 else "inout"
        if ease not in EASE:
            sys.exit("split.py: 不认识的缓动 %r(只有 %s)" % (ease, "/".join(EASE)))
        out.append((float(k[0]), tuple(float(x) for x in k[1:width + 1]), ease))
    return sorted(out, key=lambda k: k[0])


def at(kfs, t):
    if t <= kfs[0][0]:
        return kfs[0][1]
    for (t0, a, _), (t1, b, ease) in zip(kfs, kfs[1:]):
        if t <= t1:
            u = EASE[ease]((t - t0) / (t1 - t0)) if t1 > t0 else 1.0
            return tuple(x + (y - x) * u for x, y in zip(a, b))
    return kfs[-1][1]


def probe(src):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height:stream_side_data=rotation:format=duration", "-of", "json", src],
                         capture_output=True, text=True, encoding="utf-8", errors="replace", check=True).stdout
    d = json.loads(out)
    s = d["streams"][0]
    w, h = int(s["width"]), int(s["height"])
    rot = next((int(x.get("rotation", 0)) for x in s.get("side_data_list") or [] if "rotation" in x), 0)
    if abs(rot) % 180 == 90:  # ffmpeg 解码时按旋转标记转正
        w, h = h, w
    return w, h, float(d.get("format", {}).get("duration") or 0)


def window(rect, anchor, sw, sh, fit):
    """格子 (x, y, w, h) 在素材上取的窗口 (x0, y0, x1, y1)，以及主体离窗口中心偏了多少(占窗口的比例，0 = 正中)。"""
    _, _, w, h = rect
    if fit == "contain":
        return (0, 0, sw, sh), 0.0
    s = max(w / sw, h / sh)
    ww, wh = min(sw, w / s), min(sh, h / s)
    ax, ay = anchor[0] * sw, anchor[1] * sh
    x0 = min(max(ax - ww / 2, 0), sw - ww)
    y0 = min(max(ay - wh / 2, 0), sh - wh)
    off = max(abs(ax - (x0 + ww / 2)) / ww, abs(ay - (y0 + wh / 2)) / wh)
    return (x0, y0, x0 + ww, y0 + wh), off


def hex_rgb(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def reframe_anchor(path, sw, sh, start, begin):
    """reframe 的取景计划 → anchor 关键帧：素材时间换成成片时间，像素换成 0~1；没跟的那个方向取中间。"""
    plan = json.load(open(path, encoding="utf-8"))
    pw, ph = plan.get("source") or [sw, sh]
    axis = plan.get("axis")
    kfs = []
    for shot in plan.get("shots") or []:
        for t, c in shot.get("keyframes") or []:
            x, y = (c / pw, 0.5) if axis == "x" else (0.5, c / ph) if axis == "y" else (0.5, 0.5)
            kfs.append([t - start + begin, x, y, "linear"])
    return kfs or [0.5, 0.5]


def divider_rect(divider, side, span, size, t):
    """分隔线在 t 时刻的位置 → 这一格的 (x, y, 宽, 高)。分隔线位置取整后两格共用，所以两格的边每一帧都正好贴在一起；
    另一边贴画面边，给了 span 时至少有 span 宽(在画面外时整块滑进来)。"""
    W, H = size
    p = int(round(at(divider["keys"], t)[0]))
    full = W if divider["axis"] == "x" else H
    if side == 0:
        lo = min(0, p - int(round(span))) if span else 0
        a, b = lo, p
    else:
        hi = max(full, p + int(round(span))) if span else full
        a, b = p, hi
    return (a, 0, b - a, H) if divider["axis"] == "x" else (0, a, W, b - a)


class Cell:
    def __init__(self, spec, size, fps, duration, divider=None, side=0):
        self.src = spec["src"]
        self.start = float(spec.get("start", 0))
        self.begin = float(spec.get("from", 0))
        self.fit = spec.get("fit", "cover")
        self.size, self.divider, self.side, self.span = size, divider, side, float(spec.get("span", 0))
        if divider:
            if "rect" in spec:
                sys.exit("split.py: 顶层写了 divider，格子就不要再写 rect(两种写法二选一)")
            self.rect = None
        elif "rect" not in spec:
            sys.exit("split.py: %s 这一格没写 rect(或者在顶层写 divider)" % self.src)
        else:
            self.rect = keyframes(spec["rect"], 4)
        self.border = spec.get("border")
        self.radius = int(spec.get("radius", 0))
        self.sw, self.sh, dur = probe(self.src)
        anchor = spec.get("anchor", [0.5, 0.5])
        if isinstance(anchor, dict):
            anchor = reframe_anchor(anchor["reframe"], self.sw, self.sh, self.start, self.begin)
        self.anchor = keyframes(anchor, 2)
        # 只按用得到的最大尺寸解码：4K 素材放进半个 1080 画面，不必整张 4K 解出来
        need = max(max(r[2] / self.sw, r[3] / self.sh) for r in (self.rect_at(t) for t in self.key_times()))
        k = min(1.0, need * 1.05)
        self.dw, self.dh = max(2, int(self.sw * k) // 2 * 2), max(2, int(self.sh * k) // 2 * 2)
        n = max(1, int(round((duration - self.begin) * fps)) + 1)
        vf = ",".join(x for x in [spec.get("vf"), "scale=%d:%d" % (self.dw, self.dh), "fps=%s" % fps,
                                   "tpad=stop=-1:stop_mode=clone", "format=rgb24"] if x)
        self.proc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(self.start), "-i", self.src,
                                      "-an", "-vf", vf, "-frames:v", str(n), "-f", "rawvideo", "-"],
                                     stdout=subprocess.PIPE)
        self.fps = fps
        self.frame, self.read = None, 0
        self.left = dur - self.start

    def rect_at(self, t):
        return at(self.rect, t) if self.rect is not None else divider_rect(self.divider, self.side, self.span, self.size, t)

    def key_times(self):
        """格子位置的关键帧时刻(缓动单调，格子最大、最小都出现在这些时刻)。"""
        return [k[0] for k in (self.rect if self.rect is not None else self.divider["keys"])]

    def image(self, t):
        """成片 t 秒这一格用的素材帧：开播前停在 start 那一帧，之后按帧序号往下取。"""
        want = 0 if t < self.begin else int(round((t - self.begin) * self.fps))
        while self.read <= want:
            raw = self.proc.stdout.read(self.dw * self.dh * 3)
            if len(raw) < self.dw * self.dh * 3:
                break
            self.frame = Image.frombuffer("RGB", (self.dw, self.dh), raw)
            self.read += 1
        return self.frame


def draw_cell(canvas, cell, t):
    x, y, w, h = cell.rect_at(t)
    xi, yi, wi, hi = int(round(x)), int(round(y)), int(round(w)), int(round(h))
    img = cell.image(t)
    W, H = canvas.size
    if img is None or wi < 1 or hi < 1 or xi >= W or yi >= H or xi + wi <= 0 or yi + hi <= 0:
        return
    (x0, y0, x1, y1), _ = window((x, y, w, h), at(cell.anchor, t), cell.sw, cell.sh, cell.fit)
    k = cell.dw / cell.sw
    box = (x0 * k, y0 * k, x1 * k, y1 * k)
    if cell.fit == "contain":
        s = min(wi / cell.dw, hi / cell.dh)
        fw, fh = max(1, int(cell.dw * s)), max(1, int(cell.dh * s))
        (bx0, by0, bx1, by1), _ = window((x, y, w, h), (0.5, 0.5), cell.dw, cell.dh, "cover")
        tile = img.resize((max(1, wi // 8), max(1, hi // 8)), Image.BILINEAR, box=(bx0, by0, bx1, by1))
        tile = tile.filter(ImageFilter.GaussianBlur(3)).resize((wi, hi), Image.BILINEAR)
        tile.paste(img.resize((fw, fh), Image.BILINEAR), ((wi - fw) // 2, (hi - fh) // 2))
    else:
        tile = img.resize((wi, hi), Image.BILINEAR, box=box)
    if cell.border:
        bw, color = int(cell.border[0]), cell.border[1]
        ImageDraw.Draw(tile).rounded_rectangle((0, 0, wi - 1, hi - 1), radius=cell.radius, outline=hex_rgb(color), width=bw)
    mask = None
    if cell.radius:
        mask = Image.new("L", (wi, hi), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, wi - 1, hi - 1), radius=cell.radius, fill=255)
    canvas.paste(tile, (xi, yi), mask)


def plan(spec, cells):
    """每个关键帧时刻各格的窗口；主体被素材边缘挡得偏离格子中心 30% 以上的标出来。"""
    times = sorted({t for c in cells for t in c.key_times()} | {k[0] for c in cells for k in c.anchor} | {spec["duration"]})
    warn = 0
    div = cells[0].divider if cells else None
    if div:
        print("分隔线(%s)：%s" % ("竖线，x" if div["axis"] == "x" else "横线，y",
                                "  ".join("%.2fs %d" % (t, int(round(at(div["keys"], t)[0]))) for t in times)))
    for c in cells:
        print("%s(%dx%d，%s)" % (c.src, c.sw, c.sh, c.fit))
        for t in times:
            r = c.rect_at(t)
            if r[2] < 1 or r[3] < 1:
                continue
            (x0, y0, x1, y1), off = window(r, at(c.anchor, t), c.sw, c.sh, c.fit)
            mark = ""
            if off > 0.3:
                warn += 1
                mark = "  ← 窗口被素材边缘挡住，主体偏到格子边上(离中心 %.0f%%)：放宽格子或换主体位置" % (off * 100)
            print("  %5.2fs 格子 x=%4.0f y=%4.0f %4.0fx%-4.0f 取素材 (%4.0f,%4.0f)-(%4.0f,%4.0f)%s"
                  % (t, r[0], r[1], r[2], r[3], x0, y0, x1, y1, mark))
        if c.left > 0 and c.left < spec["duration"] - c.begin - 0.05:  # 图片没有时长，不提示
            print("  注意：素材从 %.2fs 起只剩 %.2fs，成片需要 %.2fs，不够的部分停在最后一帧"
                  % (c.start, c.left, spec["duration"] - c.begin))
    return warn


def main():
    if len(sys.argv) < 3 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if len(sys.argv) > 1 else 2)
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    W, H = (int(v) for v in spec["size"])
    if W % 2 or H % 2:
        sys.exit("split.py: 成片宽高要是偶数(yuv420p)")
    fps, duration = spec.get("fps", 30), float(spec["duration"])
    divider = spec.get("divider")
    if divider:
        if len(spec["cells"]) != 2:
            sys.exit("split.py: divider 只配两格(第一格在分隔线左/上，第二格在右/下)，现在有 %d 格" % len(spec["cells"]))
        if divider.get("axis") not in ("x", "y"):
            sys.exit("split.py: divider 的 axis 写 \"x\"(竖线，左右两格)或 \"y\"(横线，上下两格)")
        divider = {"axis": divider["axis"], "keys": keyframes(divider["keys"], 1)}
    for c in spec["cells"]:  # 先查写法，免得前面几格的解码已经开起来
        if divider and "rect" in c:
            sys.exit("split.py: 顶层写了 divider，格子就不要再写 rect(两种写法二选一)")
        if not divider and "rect" not in c:
            sys.exit("split.py: %s 这一格没写 rect(或者在顶层写 divider)" % c.get("src"))
    cells = [Cell(c, (W, H), fps, duration, divider, i) for i, c in enumerate(spec["cells"])]
    if sys.argv[2] == "--plan":
        plan(spec, cells)
        for c in cells:
            c.proc.kill()
        return
    out = sys.argv[2]
    plan(spec, cells)
    n = int(round(duration * fps))
    enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", "%dx%d" % (W, H), "-r", str(fps), "-i", "-", "-c:v", "libx264", "-crf", "18",
                            "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    bg = Image.new("RGB", (W, H), hex_rgb(spec.get("background", "#000000")))
    for i in range(n):
        t = i / fps
        canvas = bg.copy()
        for c in cells:
            draw_cell(canvas, c, t)
        enc.stdin.write(canvas.tobytes())
    enc.stdin.close()
    if enc.wait() != 0:
        sys.exit("split.py: 编码失败")
    for c in cells:
        c.proc.kill()
    print("写出 %s：%dx%d %.2fs %d 帧" % (out, W, H, duration, n))


if __name__ == "__main__":
    main()
