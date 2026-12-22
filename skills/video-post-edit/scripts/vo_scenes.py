#!/usr/bin/env python3
"""配音先行：把配音的逐字转写变成可以直接贴进 data.js 的时间。

用法(工作区根目录)：python3 skills/edit-composition-project-handbook/examples/vo_scenes.py transcripts/<配音素材名>.json [--max-chars 16] [--max-latin 32]

打出三样：
  1. 每句话的起止(秒)与原文 —— 场景边界放在句与句之间的停顿里：上一句的 end 到下一句的 start 之间任选一点，
     场景的 start 取停顿中点；一个场景可以覆盖好几句。
  2. bullets 场景的 at：要点和哪句话对应，就用那句话的 start 减场景的 start。
  3. captions：按标点和每条的长度上限切好的字幕(每条带起止)，贴进 data.js 的 captions。长度上限按文字分开给：
     中文(含日韩)按字数 --max-chars(缺省 16)，英文等拉丁文字按字符数 --max-latin(缺省 32，含空格，和 16 个汉字差不多宽)，
     中英混排按两者的占比合算。
转写里的 words 是不带标点、不带空格的裸词(火山)，标点只在每句的 text 里：先把 text 里的标点对回到词后面再断句，
拉丁词之间补空格。
"""
import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')
import json, math, re, sys

WIDE = re.compile(r"[\u3000-\u30ff\u3400-\u9fff\uac00-\ud7af\uf900-\ufaff\uff00-\uffef]")  # 按一个字算宽度的文字
BREAK = set("，。！？；、,.!?;：:…")  # 词后带这些标点就断开
OPEN = set("“‘（(《「『[【")  # 开引号、开括号：归到下一个词前面(直引号分不出开合，不算)


def is_word_char(c):
    return c.isalnum()  # 汉字、假名、谚文也算；标点(含全角)不算


def match(text, pos, core):
    """从 pos 起在 text 里对上词 core(跳过标点、空格，不分大小写)：返回 (词首下标, 词尾后一位) 或 None。
    转写的 text 和 words 偶尔写法不同(10 / 十)，对不上时往后最多跳过 8 个字再试，免得后面的词全跟着对不上。"""
    starts = [i for i in range(pos, len(text)) if is_word_char(text[i])][:9]
    for s in starts:
        j, k = s, 0
        while j < len(text) and k < len(core):
            c = text[j].lower()
            if is_word_char(c):
                if c != core[k]:
                    break
                k += 1
            j += 1
        if core and k == len(core):
            return s, j
    return None


def with_punct(u):
    """把 utterance.text 里的标点、空格对回到 words：返回 [(词, 开始, 结束, 词后标点, 词后有没有空格)]。
    对不上的词(转写的 text 与 words 写法不同)当作没有标点。"""
    text = u.get("text") or ""
    words = u.get("words") or [{"start": u["start"], "end": u["end"], "text": text}]
    out, pos, lead = [], 0, ""
    for w in words:
        raw = (w.get("text") or "").strip()
        core = [c.lower() for c in raw if is_word_char(c)]
        word = raw.rstrip("".join(BREAK) + "”’）)》」』]】")  # 已经带了标点的词(折回过)先去掉，统一从 text 里取
        m = match(text, pos, core)
        if m:
            first, j = m
            e = j
            while e < len(text) and not is_word_char(text[e]):
                e += 1
            tail = text[j:e]
            cut = next((i for i, c in enumerate(tail) if c in OPEN), len(tail))
            lead += "".join(c for c in text[pos:first] if c in OPEN)  # 句首的开引号
            out.append([lead + word, w["start"], w["end"], tail[:cut].strip(), tail[:cut] != tail[:cut].lstrip() or " " in tail])
            lead, pos = tail[cut:].strip(), e
        else:
            out.append([lead + word, w["start"], w["end"], "", False])
            lead = ""
    return out


def width(s, max_chars, max_latin):
    """一行占「一行上限」的比例：中文按字数、拉丁按字符数分别折算。"""
    wide = len(WIDE.findall(s))
    return wide / max_chars + (len(s) - wide) / max_latin


def latin(c):
    return c.isalnum() and not WIDE.match(c)


def join(ws):
    """词拼成一行：原文里有空格就留空格；原文没写但两边都是拉丁字母、数字，也补一个。"""
    s = ""
    for i, (w, _, _, punct, _) in enumerate(ws):
        if i and (ws[i - 1][4] or (latin(s[-1:]) and latin(w[:1]))):
            s += " "
        s += w + punct
    return s


def split_clause(ws, max_chars, max_latin):
    """一段(两个标点之间)超过一行上限时，按需要的行数均分，不留一两个字的尾巴。"""
    total = width(join(ws), max_chars, max_latin)
    soft = min(1.0, total / max(1, math.ceil(total - 1e-9)) * 1.08)
    out, cur = [], []
    for w in ws:
        if cur and width(join(cur + [w]), max_chars, max_latin) > soft:
            out.append(cur)
            cur = []
        cur.append(w)
    out.append(cur)
    return out

def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if args else 1)
    path = args[0]
    max_chars = int(args[args.index("--max-chars") + 1]) if "--max-chars" in args else 16
    max_latin = int(args[args.index("--max-latin") + 1]) if "--max-latin" in args else 32
    with open(path, encoding="utf-8") as f:
        tr = json.load(f)
    utts = [u for u in tr.get("utterances", []) if u.get("text", "").strip()]
    print(f"# {path}：{len(utts)} 句，配音总长 {tr.get('duration_sec', 0):.2f}s\n")
    print("## 每句话(start → end，括号里是到下一句的停顿)")
    for i, u in enumerate(utts):
        gap = utts[i + 1]["start"] - u["end"] if i + 1 < len(utts) else None
        tail = f"(停顿 {gap:.2f}s，场景切点可取 {u['end'] + gap / 2:.2f})" if gap is not None else ""
        print(f"{i + 1:>3}. {u['start']:7.2f} → {u['end']:7.2f}  {u['text']} {tail}")
    caps = []
    for u in utts:
        words, clause = with_punct(u), []
        for k, w in enumerate(words):
            clause.append(w)
            if k < len(words) - 1 and not any(c in BREAK for c in w[3]):
                continue
            for line in split_clause(clause, max_chars, max_latin):
                text = re.sub(r"[，。；、：,.;:]+$", "", join(line)).strip()
                if text:
                    caps.append({"start": round(line[0][1], 2), "end": round(line[-1][2], 2), "text": text})
            clause = []
    print("\n## captions(贴进 data.js)")
    print("captions: " + json.dumps(caps, ensure_ascii=False) + ",")

if __name__ == "__main__":
    main()
