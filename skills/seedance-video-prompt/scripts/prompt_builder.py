#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')
'''分层提示词组装器：把五层人像视频提示词拼成最终提示词，并追加负向词。

命令行用法：
    python prompt_builder.py --subject '28 岁女性，白衬衫，坐在窗边' \
        --micro '呼吸时锁骨起伏，自然眨眼' \
        --camera '85mm 定焦，浅景深，半身近景，缓慢横移' \
        --light '窗边自然光，逆光发丝轮廓，眼神光' \
        --motion '转头前有 0.2 秒迟疑，发丝延迟甩动' \
        --style romantic --aspect 9:16

模块用法：
    from prompt_builder import build_prompt
    prompt = build_prompt({'subject': '...', 'micro': '...'}, style='romantic')
'''

LAYER_ORDER = ('subject', 'micro', 'camera', 'light', 'motion')

LAYER_LABELS = {
    'subject': '真人质料',
    'micro': '微表情行为',
    'camera': '镜头',
    'light': '光影氛围',
    'motion': '运动物理',
}

# 这两层是现象的根，缺任何一层都会明显“有 AI 味”，必须写。
REQUIRED_LAYERS = ('subject', 'micro')

NEGATIVE_ZH = [
    '蜡像感', '塑料皮肤', '过度磨皮', '纸片人', '卡通渲染', '3D 渲染感',
    '手部畸变', '多指', '五官漂移', '面部僵硬', '死鱼眼', '口型不同步',
    '无纹理皮肤', '涂抹感', '低分辨率', '过度曝光', 'AI 感',
]

NEGATIVE_EN = [
    'waxy skin', 'plastic texture', 'over-smoothed skin', 'cardboard figure',
    'cartoon render', '3D render look', 'deformed hands', 'extra fingers',
    'face morphing', 'stiff face', 'dead eyes', 'lip sync mismatch',
    'textureless skin', 'smudged details', 'low resolution', 'overexposed',
    'AI look',
]

STYLE_PRESETS = {
    'romantic': '写实摄影，浪漫偶像剧质感，柔和暖调，情绪克制而流动，逆光发丝与眼神光',
    'urban': '写实摄影，都市情感片质感，冷暖对比，生活化场景，克制的情绪',
    'healing': '写实摄影，治愈系日常质感，自然光，缓慢的节奏',
    'suspense': '写实摄影，悬疑片质感，低调光，高对比，压抑氛围',
}

ASPECT_PRESETS = {
    '9:16': '竖屏 9:16，适合人物特写与移动端观看',
    '16:9': '横屏 16:9，适合对白近景与剧集场景',
    '1:1': '方形 1:1 构图',
    '4:3': '横屏 4:3 构图',
}


def _clean(value):
    '''压掉多余空白，去掉首尾标点。'''
    text = ' '.join(str(value).split()).strip()
    return text.strip('，,。;；、 ')


def _merge(value):
    '''字符串原样清洗；列表则逐项清洗后合并。'''
    if isinstance(value, (list, tuple)):
        return '，'.join(part for part in (_clean(item) for item in value) if part)
    return _clean(value)


def missing_layers(layers):
    '''返回缺失或为空的关键层 key（subject / micro 必写）。'''
    return [key for key in REQUIRED_LAYERS if not _merge(layers.get(key))]


def build_prompt(layers, style=None, aspect=None, include_negative=True,
                 negative_lang='zh'):
    '''把五层内容按固定顺序拼成一条最终提示词。

    layers: dict，键取 LAYER_ORDER（subject/micro/camera/light/motion），
            值可以是字符串，也可以是字符串列表。
    style:  STYLE_PRESETS 的键，或一段自定义风格描述。
    aspect: ASPECT_PRESETS 的键，或一段自定义画幅描述。
    '''
    parts = []
    for key in LAYER_ORDER:
        text = _merge(layers.get(key))
        if text:
            parts.append(text)
    if style:
        parts.append(STYLE_PRESETS.get(style, _clean(style)))
    if aspect:
        parts.append(ASPECT_PRESETS.get(aspect, _clean(aspect)))
    prompt = '，'.join(part for part in parts if part)
    if not prompt:
        raise ValueError('五层全空，无法组装提示词；至少填写 subject 与 micro。')
    if include_negative:
        negative = NEGATIVE_EN if negative_lang == 'en' else NEGATIVE_ZH
        prompt = prompt + '。负向词（避免 AI 味）：' + '，'.join(negative)
    return prompt


def main(argv=None):
    import argparse

    parser = argparse.ArgumentParser(description='分层人像视频提示词组装器')
    parser.add_argument('--subject', default='', help='第 1 层 真人质料（必写）')
    parser.add_argument('--micro', default='', help='第 2 层 微表情行为（必写）')
    parser.add_argument('--camera', default='', help='第 3 层 镜头')
    parser.add_argument('--light', default='', help='第 4 层 光影氛围')
    parser.add_argument('--motion', default='', help='第 5 层 运动物理')
    parser.add_argument('--style', default=None,
                        help='romantic / urban / healing / suspense，或自定义描述')
    parser.add_argument('--aspect', default=None,
                        help='9:16 / 16:9 / 1:1 / 4:3，或自定义描述')
    parser.add_argument('--no-negative', action='store_true', help='不追加负向词')
    parser.add_argument('--negative-lang', default='zh', choices=['zh', 'en'])
    args = parser.parse_args(argv)

    layers = {
        'subject': args.subject,
        'micro': args.micro,
        'camera': args.camera,
        'light': args.light,
        'motion': args.motion,
    }

    gaps = missing_layers(layers)
    if gaps:
        print('[WARN] 缺少必写层：' + '、'.join(LAYER_LABELS[key] for key in gaps))

    print(build_prompt(layers, style=args.style, aspect=args.aspect,
                       include_negative=not args.no_negative,
                       negative_lang=args.negative_lang))


if __name__ == '__main__':
    main()
