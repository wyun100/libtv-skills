#!/usr/bin/env python3
"""按剪辑单(edit.json)出片：成片的结构(取哪几段、什么顺序、叠什么图层、配什么声音、字幕)写在一个 JSON 里，
这个脚本按它确定地渲染。同一份剪辑单永远出同一个成片；之后要改(换一段、挪一下花字、调配乐音量、改标题字)，
改剪辑单里对应的那一项重新出片即可，用户也可以在剪辑面板里直接改这些项。

    python3 skills/edit-media-handbook-edl-exp/examples/edl/edl.py check  work/edit.json   # 校验 + 算出每一项在成片里的起止，不出片
    python3 skills/edit-media-handbook-edl-exp/examples/edl/edl.py render work/edit.json   # 出片(写到剪辑单的 output)

剪辑单(所有时间都是秒；start/end 是素材里的时间，at/dur 是成片里的时间)：

{
  "output": "out/成片.mp4",
  "size": "1080x1920", "fps": 30,                 // 可省：缺省取主轨第一段素材的
  "main": [                                       // 主轨：按顺序拼成底片(带原声)，规则同 cut.py 的 segments
    {"id": "m1", "src": "src/a.mp4", "start": 2.42, "end": 6.85},
    {"id": "m2", "src": "src/b.mp4", "start": 0, "end": 3.1, "fit": "cover", "dissolve": 0.3,
     "volume_db": -3, "filter": "eq=contrast=1.08:saturation=1.1"}
  ],
  "background": {"color": "#000000", "dur": 12},  // 只在 main 为空时用：纯色底(从零做视频、只有图层的片子)
  "pad": "blur",                                  // 主轨 contain 空出来的地方：blur 或颜色(同 cut.py)
  "grade": "eq=saturation=1.05",                  // 可省：整片画面的 ffmpeg 滤镜，在叠图层之前
  "layers": [                                     // 叠在主轨上，写在后面的盖在上面
    {"id": "pip", "kind": "video", "src": "src/c.mp4", "start": 0, "end": 4, "at": 8,
     "box": [60, 120, 420, 746], "fit": "cover", "radius": 24, "volume_db": -6},
    {"id": "logo", "kind": "image", "src": "src/logo.png", "at": 0, "dur": 5, "box": [40, 40, 200, 200], "fit": "contain"},
    {"id": "title", "kind": "html", "dir": "work/title", "at": 0, "params": {"title": "六月的风"}},
    {"id": "fx", "kind": "video", "src": "work/glow.webm", "at": 3}
  ],
  "audio": [                                      // 额外的声音：配乐、音效、配音
    {"id": "bgm", "src": "src/bgm.mp3", "start": 0, "at": 0, "volume_db": -16,
     "fade_in": 1, "fade_out": 2, "duck": true, "loop": true}
  ],
  "subtitles": {"script": "work/lines.txt", "args": ["--align", "bottom"]},
  "loudnorm": false
}

各项的含义与缺省：
- main[].fit：contain(缺省)|cover；dissolve：和前一段叠化的秒数；volume_db：这一段原声的增益；
  filter：只作用于这一段画面的 ffmpeg 滤镜(调色、锐化等逐帧滤镜，不能改时长和画幅)。
- layers[].kind：video(含透明 webm，透明通道保留)|image|html。
  box=[x, y, 宽, 高](成片像素)，缺省铺满整个画面；fit 缺省 contain(透明边)，cover 铺满裁掉多余；radius 圆角像素。
  video 的 start/end 是素材里取哪段(缺省整条)，dur 缺省 = 取的长度；image 必须写 dur；
  html 是一个 HyperFrames 合成目录(index.html，规则见手册「HyperFrames 怎么写」)，渲成透明图层，dur 缺省取合成的
  data-duration。写了 params 时会在合成目录里写 params.js(`window.__params = {...}`)，合成用
  <script src="params.js"></script> 读它：标题、文案、颜色写成 params，之后改字不用碰 HTML。
  video 图层缺省静音，写 volume_db 才出声。
- audio[]：start/end 是素材里取哪段(缺省整条)；at 是成片里从哪儿开始；dur 缺省到素材取完或成片结束；
  loop：不够长时循环；duck：主轨有人说话时自动压低(侧链压缩)；fade_in/fade_out 秒。
- subtitles：script 给台词本(逐行)，没有就用转写；args 原样传给 subs make(字体、字号、位置、颜色、描边……
  见 subs make -h)；时间按主轨的剪辑自动换算。已经写好、时间按成片算的 ASS 用 {"ass": "work/x.ass"}。字幕最后叠，
  不会被图层盖住。
- loudnorm：true 时整片响度归一到 -16 LUFS。

出片步骤：主轨交给 cut.py(帧/采样对齐、接缝淡化、叠化)→ 整片滤镜 → 依次叠图层(html 先渲成透明 webm，可并行)
→ 混入图层声音和额外声音(duck 用主轨原声做侧链)→ 字幕 → 编码。只重做变了的部分：cut.py、ffmpeg、
hyperframes-render 对参数和输入都没变的命令直接复用上次的结果。
出片后写 work/.edl/<成片名>.receipt.json：每一项实际落在成片里的起止(对齐到帧之后)、成片时长，以及剪辑单的
指纹(成片确实由这份剪辑单渲出)。
"""
import concurrent.futures as cf
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

HERE = os.path.dirname(os.path.abspath(__file__))
CUT = os.path.normpath(os.path.join(HERE, "..", "cut.py"))
WORK = "work/.edl"

TOP_KEYS = {"output", "size", "fps", "main", "background", "pad", "grade", "layers", "audio", "subtitles", "loudnorm",
            "note", "notes"}
MAIN_KEYS = {"id", "src", "start", "end", "fit", "dissolve", "volume_db", "filter", "note"}
LAYER_KEYS = {"id", "kind", "src", "dir", "start", "end", "at", "dur", "box", "fit", "radius", "opacity", "volume_db",
              "params", "note"}
AUDIO_KEYS = {"id", "src", "start", "end", "at", "dur", "volume_db", "fade_in", "fade_out", "duck", "loop", "note"}
SUB_KEYS = {"script", "args", "ass", "note"}
BG_KEYS = {"color", "dur"}


class Bad(Exception):
    pass


def die(msg):
    print("edl.py: " + msg, file=sys.stderr)
    sys.exit(1)


def sh(cmd, quiet=True):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        tail = "\n".join((r.stderr or r.stdout or "").strip().splitlines()[-15:])
        raise Bad("命令失败(%d)：%s\n%s" % (r.returncode, " ".join(shlex.quote(c) for c in cmd)[:600], tail))
    if not quiet and r.stdout.strip():
        print(r.stdout.strip())
    return r


_probe_cache = {}


def probe(path):
    if path in _probe_cache:
        return _probe_cache[path]
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "stream=codec_type,codec_name,width,height,r_frame_rate:stream_disposition=attached_pic"
                        ":stream_tags=alpha_mode:format=duration", "-of", "json", path],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise Bad("读不了素材 %s：%s" % (path, (r.stderr or "").strip()[-200:]))
    d = json.loads(r.stdout)
    v = next((s for s in d.get("streams", []) if s.get("codec_type") == "video"
              and not (s.get("disposition") or {}).get("attached_pic")), None)
    a = next((s for s in d.get("streams", []) if s.get("codec_type") == "audio"), None)
    dur = float((d.get("format") or {}).get("duration") or 0)
    info = {"duration": dur, "audio": a is not None, "video": v is not None}
    if v:
        info.update(width=int(v.get("width") or 0), height=int(v.get("height") or 0), codec=v.get("codec_name"),
                    alpha=((v.get("tags") or {}).get("alpha_mode") == "1" or (v.get("tags") or {}).get("ALPHA_MODE") == "1"))
        num, _, den = (v.get("r_frame_rate") or "30/1").partition("/")
        try:
            info["fps"] = float(num) / float(den or 1)
        except (ValueError, ZeroDivisionError):
            info["fps"] = 30.0
    _probe_cache[path] = info
    return info


def num(x, what, lo=None, hi=None, allow_none=False):
    if x is None and allow_none:
        return None
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        raise Bad("%s 要写数字(秒/像素)，现在是 %r" % (what, x))
    x = float(x)
    if lo is not None and x < lo:
        raise Bad("%s=%g 不能小于 %g" % (what, x, lo))
    if hi is not None and x > hi:
        raise Bad("%s=%g 不能大于 %g" % (what, x, hi))
    return x


def unknown(obj, allowed, where):
    extra = sorted(set(obj) - allowed)
    if extra:
        raise Bad("%s 里有不认识的字段 %s；能写的字段：%s。剪辑单表达不了的效果，用脚本做成素材文件(work/ 下)，"
                  "再作为 main 的一段或一个图层放进来" % (where, extra, "、".join(sorted(allowed))))


def parse_size(s):
    m = re.fullmatch(r"\s*(\d+)\s*[x×X:]\s*(\d+)\s*", str(s))
    if not m:
        raise Bad("size 写成 宽x高，比如 1080x1920，现在是 %r" % s)
    w, h = int(m[1]), int(m[2])
    if w % 2 or h % 2:
        raise Bad("size 的宽高要是偶数(H.264 的要求)，现在是 %dx%d" % (w, h))
    return w, h


def html_duration(index):
    try:
        txt = open(index, encoding="utf-8", errors="replace").read()
    except OSError:
        return None
    m = re.search(r'data-duration\s*=\s*["\']?([\d.]+)', txt)
    return float(m[1]) if m else None


def html_size(index):
    try:
        txt = open(index, encoding="utf-8", errors="replace").read()
    except OSError:
        return None
    w = re.search(r'data-width\s*=\s*["\']?(\d+)', txt)
    h = re.search(r'data-height\s*=\s*["\']?(\d+)', txt)
    return (int(w[1]), int(h[1])) if w and h else None


def load(path):
    try:
        raw = open(path, encoding="utf-8").read()
    except OSError as e:
        die("读不了剪辑单 %s：%s" % (path, e))
    try:
        edl = json.loads(raw)
    except json.JSONDecodeError as e:
        die("%s 不是合法 JSON(第 %d 行第 %d 列)：%s。注意 JSON 里不能写注释和结尾多余的逗号" % (path, e.lineno, e.colno, e.msg))
    if not isinstance(edl, dict):
        die("剪辑单的最外层要是一个对象 {...}")
    return edl, hashlib.sha256(raw.encode("utf-8")).hexdigest()


def validate(edl):
    """校验并补缺省，返回 (规范化后的剪辑单, 提醒)。错误抛 Bad，消息里写怎么改。"""
    warns = []
    unknown(edl, TOP_KEYS, "剪辑单")
    out = edl.get("output")
    if not isinstance(out, str) or not out.strip():
        raise Bad("要写 output(成片路径，放在 out/ 下，比如 out/成片.mp4)")
    if not out.lower().endswith((".mp4", ".mov", ".webm")):
        raise Bad("output 要是视频文件(.mp4)，现在是 %r；只出声音、只出图片的需求不用剪辑单" % out)
    main = edl.get("main") or []
    if not isinstance(main, list):
        raise Bad("main 要是一个列表")
    norm = {"output": out, "main": [], "layers": [], "audio": [], "pad": edl.get("pad") or "blur",
            "grade": edl.get("grade") or "", "loudnorm": bool(edl.get("loudnorm")), "subtitles": None}
    ids = set()

    def take_id(item, prefix, i):
        iid = item.get("id") or "%s%d" % (prefix, i + 1)
        if not isinstance(iid, str) or not re.fullmatch(r"[A-Za-z0-9_\-]{1,40}", iid):
            raise Bad("id 只能用字母、数字、_、-，现在是 %r" % iid)
        if iid in ids:
            raise Bad("id %r 重复了，每一项的 id 要不一样" % iid)
        ids.add(iid)
        return iid

    for i, m in enumerate(main):
        where = "main 第 %d 项" % (i + 1)
        if not isinstance(m, dict):
            raise Bad("%s 要是对象 {\"src\":..., \"start\":..., \"end\":...}" % where)
        unknown(m, MAIN_KEYS, where)
        src = m.get("src")
        if not isinstance(src, str) or not os.path.isfile(src):
            raise Bad("%s 的 src %r 不是工作区里的文件" % (where, src))
        info = probe(src)
        a = num(m.get("start", 0), where + " start", 0)
        b = num(m.get("end", info["duration"]), where + " end", 0)
        if b > info["duration"] + 0.05:
            warns.append("%s 的 end=%.2f 超出素材时长 %.2f，按素材结尾算" % (where, b, info["duration"]))
            b = info["duration"]
        if b - a < 0.04:
            raise Bad("%s 的 start=%.3f、end=%.3f 太短或倒过来了" % (where, a, b))
        fit = m.get("fit") or "contain"
        if fit not in ("contain", "cover"):
            raise Bad("%s 的 fit 只能是 contain 或 cover" % where)
        dis = num(m.get("dissolve", 0) or 0, where + " dissolve", 0)
        if dis and i == 0:
            raise Bad("main 第 1 项没有前一段，不能写 dissolve")
        flt = m.get("filter") or ""
        if flt and not isinstance(flt, str):
            raise Bad("%s 的 filter 要是 ffmpeg 滤镜字符串" % where)
        if re.search(r"(^|[,;\[])\s*(trim|setpts|scale|crop|pad|fps|select|tpad|reverse)\b", flt or ""):
            raise Bad("%s 的 filter 里不能改时长、帧率和画幅(trim/setpts/scale/crop/pad/fps/select/tpad/reverse)；"
                      "要变速、裁切，先用脚本把这段做成素材文件，再放进 main" % where)
        norm["main"].append({"id": take_id(m, "m", i), "src": src, "start": a, "end": b, "fit": fit, "dissolve": dis,
                             "volume_db": num(m.get("volume_db", 0) or 0, where + " volume_db", -60, 30),
                             "filter": flt, "info": info})
    for i in range(1, len(norm["main"])):
        d = norm["main"][i]["dissolve"]
        if d:
            prev, cur = norm["main"][i - 1], norm["main"][i]
            if d >= min(prev["end"] - prev["start"], cur["end"] - cur["start"]):
                raise Bad("main 第 %d 项的 dissolve=%.2f 要短于它和前一段各自的长度" % (i + 1, d))

    if norm["main"]:
        if edl.get("background"):
            warns.append("main 不为空时 background 不起作用")
        first = next((m for m in norm["main"] if m["info"]["video"]), None)
        if not first:
            raise Bad("main 里没有一段带画面的素材；只出声音的需求不用剪辑单")
    else:
        bg = edl.get("background")
        if not isinstance(bg, dict):
            raise Bad("main 是空的：要写 background {\"color\": \"#000000\", \"dur\": 秒数} 作为底，再在 layers 里叠内容")
        unknown(bg, BG_KEYS, "background")
        norm["background"] = {"color": bg.get("color") or "#000000", "dur": num(bg.get("dur"), "background.dur", 0.1)}
        if not edl.get("size"):
            raise Bad("main 是空的时要写 size(比如 1080x1920)")
    if edl.get("size"):
        norm["size"] = parse_size(edl["size"])
    else:
        info = first["info"]
        norm["size"] = (info["width"] - info["width"] % 2, info["height"] - info["height"] % 2)
    if edl.get("fps"):
        norm["fps"] = num(edl["fps"], "fps", 1, 120)
    else:
        norm["fps"] = round(first["info"]["fps"], 3) if norm["main"] else 30.0

    W, H = norm["size"]
    for i, l in enumerate(edl.get("layers") or []):
        where = "layers 第 %d 项" % (i + 1)
        if not isinstance(l, dict):
            raise Bad("%s 要是对象" % where)
        unknown(l, LAYER_KEYS, where)
        kind = l.get("kind")
        if kind not in ("video", "image", "html"):
            raise Bad("%s 的 kind 只能是 video、image、html" % where)
        item = {"id": take_id(l, "l", i), "kind": kind, "at": num(l.get("at", 0) or 0, where + " at", 0),
                "fit": l.get("fit") or "contain", "radius": num(l.get("radius", 0) or 0, where + " radius", 0),
                "opacity": num(l.get("opacity", 1) if l.get("opacity") is not None else 1, where + " opacity", 0, 1),
                "volume_db": num(l.get("volume_db"), where + " volume_db", -60, 30, allow_none=True)}
        if item["fit"] not in ("contain", "cover"):
            raise Bad("%s 的 fit 只能是 contain 或 cover" % where)
        box = l.get("box")
        if box is None:
            box = [0, 0, W, H]
        if not (isinstance(box, list) and len(box) == 4):
            raise Bad("%s 的 box 写成 [x, y, 宽, 高](成片像素)" % where)
        box = [int(round(num(v, where + " box", -100000))) for v in box]
        if box[2] < 2 or box[3] < 2:
            raise Bad("%s 的 box 宽高太小" % where)
        box[2] -= box[2] % 2
        box[3] -= box[3] % 2
        item["box"] = box
        if box[0] >= W or box[1] >= H or box[0] + box[2] <= 0 or box[1] + box[3] <= 0:
            warns.append("%s 的 box 完全在画面外，看不见" % where)
        if kind in ("video", "image"):
            src = l.get("src")
            if not isinstance(src, str) or not os.path.isfile(src):
                raise Bad("%s 的 src %r 不是工作区里的文件" % (where, src))
            item["src"] = src
            info = probe(src)
            item["info"] = info
            if kind == "video":
                if not info["video"]:
                    raise Bad("%s 的 %s 没有画面；声音放 audio 里" % (where, src))
                a = num(l.get("start", 0) or 0, where + " start", 0)
                b = num(l.get("end", info["duration"]), where + " end", 0)
                b = min(b, info["duration"])
                if b - a < 0.04:
                    raise Bad("%s 的 start/end 太短或倒过来了" % where)
                item["start"], item["end"] = a, b
                item["dur"] = num(l.get("dur", b - a), where + " dur", 0.04)
                if item["dur"] > b - a + 0.05:
                    warns.append("%s 的 dur 比取的素材长，素材放完后停在最后一帧" % where)
                if item["volume_db"] is not None and not info["audio"]:
                    warns.append("%s 写了 volume_db 但 %s 没有声音" % (where, src))
            else:
                item["dur"] = num(l.get("dur"), where + " dur(image 必须写)", 0.04)
        else:
            d = l.get("dir")
            if not isinstance(d, str) or not os.path.isfile(os.path.join(d, "index.html")):
                raise Bad("%s 的 dir %r 下没有 index.html" % (where, d))
            item["dir"] = d.rstrip("/")
            hd = html_duration(os.path.join(d, "index.html"))
            dur = l.get("dur", hd)
            if dur is None:
                raise Bad("%s 的合成没写 data-duration，也没给 dur" % where)
            item["dur"] = num(dur, where + " dur", 0.04)
            if hd and item["dur"] > hd + 0.05:
                warns.append("%s 的 dur=%.2f 比合成的 data-duration=%.2f 长，多出来的部分是空的" % (where, item["dur"], hd))
            params = l.get("params")
            if params is not None and not isinstance(params, dict):
                raise Bad("%s 的 params 要是对象 {\"键\": 值}" % where)
            item["params"] = params
            if params is not None:
                txt = open(os.path.join(d, "index.html"), encoding="utf-8", errors="replace").read()
                if "params.js" not in txt:
                    warns.append("%s 写了 params，但 %s/index.html 没有引用 params.js，改 params 不会生效" % (where, d))
            hs = html_size(os.path.join(d, "index.html"))
            if hs and hs != (box[2], box[3]):
                warns.append("%s 的合成是 %dx%d，box 是 %dx%d，会按 fit=%s 缩放" % (where, hs[0], hs[1], box[2], box[3], item["fit"]))
            if item["volume_db"] is not None:
                warns.append("%s 是 html 图层，没有声音，volume_db 不起作用" % where)
        norm["layers"].append(item)

    for i, a in enumerate(edl.get("audio") or []):
        where = "audio 第 %d 项" % (i + 1)
        if not isinstance(a, dict):
            raise Bad("%s 要是对象" % where)
        unknown(a, AUDIO_KEYS, where)
        src = a.get("src")
        if not isinstance(src, str) or not os.path.isfile(src):
            raise Bad("%s 的 src %r 不是工作区里的文件" % (where, src))
        info = probe(src)
        if not info["audio"]:
            raise Bad("%s 的 %s 没有声音" % (where, src))
        st = num(a.get("start", 0) or 0, where + " start", 0)
        en = num(a.get("end", info["duration"]), where + " end", 0)
        en = min(en, info["duration"])
        if en - st < 0.02:
            raise Bad("%s 的 start/end 太短或倒过来了" % where)
        norm["audio"].append({"id": take_id(a, "a", i), "src": src, "start": st, "end": en,
                              "at": num(a.get("at", 0) or 0, where + " at", 0),
                              "dur": num(a.get("dur"), where + " dur", 0.02, allow_none=True),
                              "volume_db": num(a.get("volume_db", 0) or 0, where + " volume_db", -60, 30),
                              "fade_in": num(a.get("fade_in", 0) or 0, where + " fade_in", 0),
                              "fade_out": num(a.get("fade_out", 0) or 0, where + " fade_out", 0),
                              "duck": bool(a.get("duck")), "loop": bool(a.get("loop"))})

    sub = edl.get("subtitles")
    if sub:
        if not isinstance(sub, dict):
            raise Bad("subtitles 要是对象 {\"script\": ..., \"args\": [...]} 或 {\"ass\": ...}")
        unknown(sub, SUB_KEYS, "subtitles")
        if sub.get("ass"):
            if not os.path.isfile(sub["ass"]):
                raise Bad("subtitles.ass %r 不是工作区里的文件" % sub["ass"])
            norm["subtitles"] = {"ass": sub["ass"]}
        else:
            if not norm["main"]:
                raise Bad("main 是空的，没有可以对齐的人声：字幕用 {\"ass\": ...} 自己给，或者做成 html 图层")
            args = sub.get("args") or []
            if not (isinstance(args, list) and all(isinstance(x, str) for x in args)):
                raise Bad("subtitles.args 要是字符串列表，比如 [\"--align\", \"bottom\"]")
            for bad in ("--timeline", "--video", "--out"):
                if bad in args:
                    raise Bad("subtitles.args 里不用写 %s，edl.py 会自己填" % bad)
            if sub.get("script") and not os.path.isfile(sub["script"]):
                raise Bad("subtitles.script %r 不是工作区里的文件" % sub["script"])
            norm["subtitles"] = {"script": sub.get("script"), "args": args}
    return norm, warns


def snap(t, fps):
    return round(t * fps) / fps


def expected_main(norm):
    """不出片时按帧对齐估一个主轨时间表(cut.py 的规则)：[(id, 成片起, 成片止)]。"""
    fps, t, rows = norm["fps"], 0.0, []
    for m in norm["main"]:
        a, b = snap(m["start"], fps), snap(m["end"], fps)
        t -= snap(m["dissolve"], fps)
        rows.append((m["id"], t, t + b - a))
        t += b - a
    return rows, t


def report_check(norm, warns):
    rows, total = expected_main(norm) if norm["main"] else ([], norm["background"]["dur"])
    lines = ["成片 %dx%d @%gfps，约 %.2fs" % (norm["size"][0], norm["size"][1], norm["fps"], total)]
    for (iid, a, b), m in zip(rows, norm["main"]):
        lines.append("  main %-8s %6.2f-%6.2f  ← %s %.2f-%.2f%s" % (iid, a, b, m["src"], m["start"], m["end"],
                                                                 "  叠化 %.2f" % m["dissolve"] if m["dissolve"] else ""))
    for l in norm["layers"]:
        end = l["at"] + l["dur"]
        lines.append("  layer %-7s %6.2f-%6.2f  %s %s box=%s" % (l["id"], l["at"], end, l["kind"], l.get("src") or l.get("dir"),
                                                                l["box"]))
        if l["at"] >= total:
            warns.append("图层 %s 从 %.2fs 开始，成片只有 %.2fs，看不见" % (l["id"], l["at"], total))
        elif end > total + 0.05:
            warns.append("图层 %s 到 %.2fs 才结束，成片 %.2fs 处就截断了" % (l["id"], end, total))
    for a in norm["audio"]:
        lines.append("  audio %-7s 从 %6.2f 起  ← %s %.2f-%.2f  %+.0fdB%s%s" % (
            a["id"], a["at"], a["src"], a["start"], a["end"], a["volume_db"], " 循环" if a["loop"] else "",
            " 人声处压低" if a["duck"] else ""))
        if a["at"] >= total:
            warns.append("声音 %s 从 %.2fs 开始，成片只有 %.2fs，听不见" % (a["id"], a["at"], total))
    if norm["subtitles"]:
        lines.append("  subtitles %s" % (norm["subtitles"].get("ass") or "按转写/台词本生成"))
    return lines


# ---------------- 出片 ----------------

def ensure_dir(p):
    os.makedirs(p, exist_ok=True)


def color_hex(c):
    c = str(c).strip()
    if re.fullmatch(r"#?[0-9a-fA-F]{6}", c):
        return "0x" + c.lstrip("#")
    return c


def prep_filtered(m):
    """main 里带 filter 的一段：先把这一段(前后各留 1 秒，给叠化和取整用)套上滤镜做成中间文件。"""
    margin = 1.0
    a = max(0.0, m["start"] - margin)
    b = min(m["info"]["duration"], m["end"] + margin)
    key = hashlib.sha1(json.dumps([m["src"], os.path.getmtime(m["src"]), a, b, m["filter"]]).encode()).hexdigest()[:16]
    out = os.path.join(WORK, "seg", "%s-%s.mp4" % (m["id"], key))
    if not os.path.isfile(out):
        ensure_dir(os.path.dirname(out))
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", "%.3f" % a, "-i", m["src"], "-t", "%.3f" % (b - a),
               "-vf", m["filter"], "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p"]
        cmd += ["-c:a", "pcm_s16le"] if m["info"]["audio"] else ["-an"]
        tmp = out + ".tmp.mov"
        sh(cmd + [tmp])
        os.replace(tmp, out)
    return out, m["start"] - a


def build_main(norm, base_name):
    """主轨 → work/.edl/<名>.main.mp4，返回 (路径, {id: (成片起, 成片止)}, 成片时长)。"""
    W, H = norm["size"]
    fps = norm["fps"]
    out = os.path.join(WORK, base_name + ".main.mp4")
    if not norm["main"]:
        bg = norm["background"]
        sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
            "color=c=%s:s=%dx%d:r=%g:d=%.3f" % (color_hex(bg["color"]), W, H, fps, bg["dur"]),
            "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "%.3f" % bg["dur"],
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", out])
        return out, {}, probe(out)["duration"]
    segs, back = [], []
    for m in norm["main"]:
        src, a, b = m["src"], m["start"], m["end"]
        if m["filter"]:
            src, off = prep_filtered(m)
            a, b = off, off + (m["end"] - m["start"])
        seg = {"src": src, "start": round(a, 6), "end": round(b, 6), "fit": m["fit"]}
        if m["dissolve"]:
            seg["dissolve"] = m["dissolve"]
        segs.append(seg)
        back.append((m["id"], src, seg["start"], seg["end"]))
    plan = os.path.join(WORK, base_name + ".main.plan.json")
    with open(plan, "w", encoding="utf-8") as f:
        json.dump({"segments": segs}, f, ensure_ascii=False, indent=1)
    cmd = [sys.executable, CUT, out, "--plan", plan, "--size", "%dx%d" % (W, H), "--fps", "%g" % fps, "--pad", norm["pad"]]
    r = sh(cmd)
    for line in (r.stdout + r.stderr).splitlines():
        if "接缝" in line or "跳过" in line:
            print("  " + line.strip())
    with open(out + ".cuts.json", encoding="utf-8") as f:
        rep = json.load(f)
    rows = rep["segments"]
    # cut.py 会把同一素材首尾相接的相邻段并成一段：按顺序把每一项对回它落在哪一行
    windows, j = {}, 0
    for iid, src, a, b in back:
        while j < len(rows):
            r_ = rows[j]
            if r_["source"] == src and r_["source_start"] - 0.06 <= a and b <= r_["source_end"] + 0.06:
                s = r_["output_start"] + max(0.0, a - r_["source_start"])
                windows[iid] = (round(s, 3), round(min(r_["output_end"], s + (b - a)), 3))
                if b >= r_["source_end"] - 0.06:
                    j += 1
                break
            j += 1
    return out, windows, rep["output_duration"]


def render_html(l, W, H, fps):
    d = l["dir"]
    if l["params"] is not None:
        js = "window.__params = %s;\n" % json.dumps(l["params"], ensure_ascii=False)
        p = os.path.join(d, "params.js")
        if not os.path.isfile(p) or open(p, encoding="utf-8").read() != js:
            with open(p, "w", encoding="utf-8") as f:
                f.write(js)
    out = os.path.join(WORK, "layers", "%s.webm" % l["id"])
    ensure_dir(os.path.dirname(out))
    sh(["hyperframes-render", "--input", os.path.join(d, "index.html"), "--output", out, "--format", "webm",
        "--fps", "%g" % round(fps)])
    return out


def round_mask(w, h, r):
    from PIL import Image, ImageDraw
    p = os.path.join(WORK, "mask", "r%d_%dx%d.png" % (r, w, h))
    if not os.path.isfile(p):
        ensure_dir(os.path.dirname(p))
        im = Image.new("L", (w, h), 0)
        ImageDraw.Draw(im).rounded_rectangle([0, 0, w - 1, h - 1], radius=r, fill=255)
        im.save(p)
    return p


def build_subs(norm, main_path, base_name):
    sub = norm["subtitles"]
    if not sub:
        return None
    if sub.get("ass"):
        return sub["ass"]
    out = os.path.join(WORK, base_name + ".subs.ass")
    cmd = ["subs", "make", "--timeline", main_path + ".cuts.json", "--video", main_path, "--out", out]
    if sub.get("script"):
        cmd += ["--script", sub["script"]]
    r = sh(cmd + sub["args"])
    for line in (r.stdout + r.stderr).strip().splitlines()[-3:]:
        print("  subs: " + line.strip())
    return out


def esc_filter_path(p):
    return os.path.abspath(p).replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def render(norm, edl_path, edl_hash):
    W, H = norm["size"]
    fps = norm["fps"]
    base_name = os.path.splitext(os.path.basename(norm["output"]))[0]
    ensure_dir(WORK)
    ensure_dir(os.path.dirname(norm["output"]) or ".")

    # html 图层并行渲(和主轨同时)
    htmls = [l for l in norm["layers"] if l["kind"] == "html"]
    workers = max(1, min(len(htmls), (os.cpu_count() or 4) // 2))
    with cf.ThreadPoolExecutor(max_workers=workers + 1) as ex:
        fut_main = ex.submit(build_main, norm, base_name)
        futs = {l["id"]: ex.submit(render_html, l, W, H, fps) for l in htmls}
        main_path, windows, total = fut_main.result()
        rendered = {k: f.result() for k, f in futs.items()}
    main_info = probe(main_path)
    subs = build_subs(norm, main_path, base_name)

    inputs = ["-i", main_path]
    fc = []
    vcur = "[0:v]"
    if norm["grade"]:
        fc.append("%s%s[g0]" % (vcur, norm["grade"]))
        vcur = "[g0]"
    audio_ins = []  # (标签, 是否 duck)
    idx = 1
    for n, l in enumerate(norm["layers"]):
        x, y, bw, bh = l["box"]
        if l["kind"] == "video":
            src = l["src"]
            if l["info"].get("alpha") or (src.lower().endswith(".webm") and l["info"].get("codec") in ("vp9", "vp8")):
                inputs += ["-c:v", "libvpx-vp9" if l["info"].get("codec") == "vp9" else "libvpx"]
            inputs += ["-ss", "%.3f" % l["start"], "-t", "%.3f" % (l["end"] - l["start"]), "-i", src]
        elif l["kind"] == "image":
            inputs += ["-loop", "1", "-t", "%.3f" % l["dur"], "-framerate", "%g" % fps, "-i", l["src"]]
        else:
            inputs += ["-c:v", "libvpx-vp9", "-i", rendered[l["id"]]]
        vi = idx
        idx += 1
        chain = "[%d:v]fps=%g,format=rgba," % (vi, fps)
        if l["fit"] == "cover":
            chain += "scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d" % (bw, bh, bw, bh)
        else:
            chain += "scale=%d:%d:force_original_aspect_ratio=decrease,pad=%d:%d:(ow-iw)/2:(oh-ih)/2:color=black@0" % (bw, bh, bw, bh)
        if l["kind"] == "video" and l["dur"] > l["end"] - l["start"] + 0.02:
            chain += ",tpad=stop_mode=clone:stop_duration=%.3f" % (l["dur"] - (l["end"] - l["start"]))
        chain += ",trim=duration=%.3f" % l["dur"]
        if l["opacity"] < 1:
            chain += ",colorchannelmixer=aa=%.3f" % l["opacity"]
        lab = "l%d" % n
        if l["radius"] > 0:
            inputs += ["-loop", "1", "-i", round_mask(bw, bh, int(l["radius"]))]
            mi = idx
            idx += 1
            fc.append(chain + "[%sc]" % lab)
            fc.append("[%d:v]format=gray,scale=%d:%d[%sm]" % (mi, bw, bh, lab))
            fc.append("[%sc][%sm]alphamerge,setpts=PTS-STARTPTS+%.3f/TB[%s]" % (lab, lab, l["at"], lab))
        else:
            fc.append(chain + ",setpts=PTS-STARTPTS+%.3f/TB[%s]" % (l["at"], lab))
        nxt = "[v%d]" % n
        fc.append("%s[%s]overlay=%d:%d:eof_action=pass:enable='between(t,%.3f,%.3f)'%s" % (
            vcur, lab, x, y, l["at"], l["at"] + l["dur"], nxt))
        vcur = nxt
        if l["kind"] == "video" and l["volume_db"] is not None and l["volume_db"] > -60 and l["info"]["audio"]:
            ms = int(round(l["at"] * 1000))
            fc.append("[%d:a]aresample=48000,aformat=channel_layouts=stereo,volume=%gdB,atrim=duration=%.3f,"
                      "adelay=%d:all=1[la%d]" % (vi, l["volume_db"], l["dur"], ms, n))
            audio_ins.append(("[la%d]" % n, False))
    if subs:
        fc.append("%sass='%s'[vs]" % (vcur, esc_filter_path(subs)))
        vcur = "[vs]"
    fc.append("%sformat=yuv420p[vout]" % vcur)

    # 主轨原声：逐段增益
    acur = "[0:a]" if main_info["audio"] else None
    if acur is None:
        fc.append("anullsrc=r=48000:cl=stereo,atrim=duration=%.3f[a0]" % total)
        acur = "[a0]"
    vols = [(windows.get(m["id"]), m["volume_db"]) for m in norm["main"] if m["volume_db"]]
    for k, (w, db) in enumerate(vols):
        if not w:
            continue
        fc.append("%svolume=%gdB:enable='between(t,%.3f,%.3f)'[mv%d]" % (acur, db, w[0], w[1], k))
        acur = "[mv%d]" % k
    fc.append("%saresample=48000,aformat=channel_layouts=stereo,asplit=2[amain][akey]" % acur)
    for k, a in enumerate(norm["audio"]):
        seg = a["end"] - a["start"]
        avail = total - a["at"]
        dur = min(a["dur"] if a["dur"] else (avail if a["loop"] else seg), avail)
        if dur <= 0.02:
            continue
        if a["loop"] and dur > seg:
            inputs += ["-stream_loop", "-1"]
        inputs += ["-ss", "%.3f" % a["start"], "-t", "%.3f" % (dur if a["loop"] else min(seg, dur)), "-i", a["src"]]
        ai = idx
        idx += 1
        ch = "[%d:a]aresample=48000,aformat=channel_layouts=stereo,volume=%gdB" % (ai, a["volume_db"])
        if a["fade_in"]:
            ch += ",afade=t=in:st=0:d=%.3f" % a["fade_in"]
        if a["fade_out"]:
            ch += ",afade=t=out:st=%.3f:d=%.3f" % (max(0.0, dur - a["fade_out"]), a["fade_out"])
        ch += ",atrim=duration=%.3f,adelay=%d:all=1" % (dur, int(round(a["at"] * 1000)))
        fc.append(ch + "[ax%d]" % k)
        audio_ins.append(("[ax%d]" % k, a["duck"]))
    ducked = [lab for lab, d in audio_ins if d]
    plain = [lab for lab, d in audio_ins if not d]
    mix_in = ["[amain]"] + plain
    if ducked:
        if len(ducked) > 1:
            fc.append("%samix=inputs=%d:normalize=0:duration=longest[dmix]" % ("".join(ducked), len(ducked)))
            dlab = "[dmix]"
        else:
            dlab = ducked[0]
        fc.append("%s[akey]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=400:makeup=1[duck]" % dlab)
        mix_in.append("[duck]")
    else:
        fc.append("[akey]anullsink")
    if len(mix_in) > 1:
        fc.append("%samix=inputs=%d:normalize=0:duration=first,alimiter=limit=0.95[aout0]" % ("".join(mix_in), len(mix_in)))
    else:
        fc.append("[amain]anull[aout0]")
    if norm["loudnorm"]:
        fc.append("[aout0]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[aout]")
    else:
        fc.append("[aout0]anull[aout]")

    out = norm["output"]
    tmp = out + ".edl-tmp" + os.path.splitext(out)[1]
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"] + inputs + [
        "-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]", "-t", "%.3f" % total,
        "-r", "%g" % fps, "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", tmp]
    with open(os.path.join(WORK, base_name + ".ffmpeg.txt"), "w", encoding="utf-8") as f:
        f.write(" ".join(shlex.quote(c) for c in cmd) + "\n")
    sh(cmd)
    os.replace(tmp, out)
    got = probe(out)
    receipt = {
        "edl": edl_path, "edl_sha256": edl_hash, "output": out,
        "output_sha256": hashlib.sha256(open(out, "rb").read()).hexdigest(),
        "size": [W, H], "fps": fps, "duration": round(got["duration"], 3),
        "main": [{"id": m["id"], "src": m["src"], "start": m["start"], "end": m["end"],
                  "output": list(windows.get(m["id"], ()))} for m in norm["main"]],
        "layers": [{"id": l["id"], "kind": l["kind"], "output": [l["at"], round(min(total, l["at"] + l["dur"]), 3)],
                    "box": l["box"]} for l in norm["layers"]],
        "audio": [{"id": a["id"], "src": a["src"], "at": a["at"]} for a in norm["audio"]],
        "subtitles": subs,
    }
    with open(os.path.join(WORK, base_name + ".receipt.json"), "w", encoding="utf-8") as f:
        json.dump(receipt, f, ensure_ascii=False, indent=1)
    with open(os.path.join(WORK, base_name + ".edit.json"), "w", encoding="utf-8") as f:
        f.write(open(edl_path, encoding="utf-8").read())
    return receipt


def main():
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)
    if len(sys.argv) < 3 or sys.argv[1] not in ("check", "render"):
        print(__doc__)
        sys.exit(2)
    cmd, path = sys.argv[1], sys.argv[2]
    edl, h = load(path)
    try:
        norm, warns = validate(edl)
    except Bad as e:
        die(str(e))
    if cmd == "check":
        for line in report_check(norm, warns):
            print(line)
        for w in warns:
            print("提醒：" + w)
        try:
            script_disp = os.path.relpath(__file__)
        except ValueError:
            script_disp = os.path.abspath(__file__)
        print("剪辑单可以出片：python3 %s render %s" % (script_disp, path))
        return
    try:
        rc = render(norm, path, h)
    except Bad as e:
        die(str(e))
    print("edl.py: %s，%dx%d，%.2fs" % (rc["output"], rc["size"][0], rc["size"][1], rc["duration"]))
    for m in rc["main"]:
        if m["output"]:
            print("  main %-8s 成片 %.2f-%.2f" % (m["id"], m["output"][0], m["output"][1]))
    for l in rc["layers"]:
        print("  layer %-7s 成片 %.2f-%.2f" % (l["id"], l["output"][0], l["output"][1]))
    for w in warns:
        print("提醒：" + w)
    print("对照表在 %s" % os.path.join(WORK, os.path.splitext(os.path.basename(rc["output"]))[0] + ".receipt.json"))


if __name__ == "__main__":
    main()
