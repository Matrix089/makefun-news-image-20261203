# Draw the 3 December 2026 world-news summary image (1024x1024 PNG).
# Original code written for this entry. Run: python3 draw.py
# Writes entry.png next to this file. No network, no randomness,
# no clock: the same input always produces the same bytes.
import math
import re
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (247, 245, 239)
NAVY = (20, 33, 61)
GOLD = (201, 162, 39)
INK = (28, 28, 28)
BODY = (68, 68, 68)
MUTED = (138, 133, 120)
CARD = (255, 255, 255)
BORDER = (227, 222, 210)
WHITE = (255, 255, 255)
STAR = (245, 197, 24)

SANS_B = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
SANS_R = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
SERIF_B = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"


def font(path, size):
    return ImageFont.truetype(path, size)


TITLE_F = font(SERIF_B, 50)
SUB_F = font(SANS_R, 20)
TAG_F = font(SANS_B, 16)
HEAD_F = font(SANS_B, 27)
BODY_F = font(SANS_R, 19)
SRC_F = font(SANS_R, 15)
FOOT_F = font(SANS_R, 14)

# (tag, accent colour, headline, fact, source line)
STORIES = [
    ("中东 · MIDDLE EAST", (176, 58, 46),
     "伊朗油轮在霍尔木兹海峡触雷爆炸",
     "革命卫队称油轮经南侧“未经授权航道”离开时触雷起火，船名未公布。",
     "Reuters · Al Arabiya"),
    ("乌克兰 · UKRAINE", (202, 111, 30),
     "俄军袭击基辅商场，4 死 12 伤",
     "导弹击中奥博隆区商场屋顶并起火；全市另有 1 人死亡，连续第三天白天遇袭。",
     "AP · Al Jazeera"),
    ("气候 · CLIMATE", (30, 132, 73),
     "全球 11 月升温首破 2°C 大关",
     "哥白尼数据显示 11 月均温比工业化前高 2.05°C，创纪录；11 月 28 日单日达 +2.3°C。",
     "AFP · CNN"),
    ("科技 · TECH", (36, 113, 163),
     "FLUX 3.1 发布：1MP 图片 3 秒生成",
     "Black Forest Labs 新图像模型最高支持 16MP（4K），Fast $0.015/张，Quality $0.030/张。",
     "Black Forest Labs · OpenRouter"),
    ("欧洲 · EUROPE", (125, 60, 152),
     "丹麦加入法国核威慑合作",
     "弗雷泽里克森在巴黎与马克龙签署合作意向声明；不包括在丹麦部署核武器。",
     "Reuters · Élysée"),
    ("尼泊尔 · NEPAL", (20, 143, 119),
     "尼泊尔宣布 3,915 名失踪者死亡",
     "8 月 26 日冰川洪水失踪者正式宣告死亡，总死亡人数升至 5,366 人。",
     "AFP · CNN"),
]

TOKEN = re.compile(r"[A-Za-z0-9][A-Za-z0-9.,$%]*|.")
# Punctuation that must never start a line: glue it to the token before it.
GLUE_PUNCT = set("，。、；：）」』！？％")
# Opening brackets must never end a line: glue them to the token after them.
OPEN_PUNCT = set("（(「『【")


def _tokens(text):
    toks = TOKEN.findall(text)
    out = []
    for tok in toks:
        if tok in GLUE_PUNCT and out and out[-1] != " ":
            out[-1] += tok
        else:
            out.append(tok)
    merged = []
    i = 0
    while i < len(out):
        if out[i] in OPEN_PUNCT and i + 1 < len(out) and out[i + 1] != " ":
            merged.append(out[i] + out[i + 1])
            i += 2
        else:
            merged.append(out[i])
            i += 1
    return merged


def wrap(text, fnt, max_w):
    """Greedy wrap; Latin words stay whole, CJK breaks per character."""
    lines, cur = [], ""
    for tok in _tokens(text):
        if tok == " ":
            if fnt.getlength(cur + " ") <= max_w:
                cur += " "
            continue
        if fnt.getlength(cur + tok) <= max_w:
            cur += tok
        else:
            if cur:
                lines.append(cur)
            cur = tok
    if cur:
        lines.append(cur)
    return lines


def text_center(d, cx, y, s, fnt, fill):
    w = fnt.getlength(s)
    d.text((cx - w / 2, y), s, font=fnt, fill=fill)


def starburst(d, cx, cy, r, fill):
    pts = []
    for i in range(16):
        ang = 3.14159265 * i / 8
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang),
                    cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)


def icon_tanker(d, cx, cy, r):
    # hull + containers + blast star + waves
    d.polygon([(cx - 22, cy + 2), (cx + 22, cy + 2), (cx + 16, cy + 13),
               (cx - 16, cy + 13)], fill=WHITE)
    d.rectangle([cx - 16, cy - 8, cx - 6, cy + 1], fill=WHITE)
    d.rectangle([cx - 3, cy - 8, cx + 7, cy + 1], fill=WHITE)
    d.rectangle([cx + 10, cy - 8, cx + 18, cy + 1], fill=WHITE)
    starburst(d, cx, cy - 17, 9, STAR)
    d.arc([cx - 22, cy + 15, cx + 22, cy + 25], 0, 180, fill=WHITE, width=2)
    d.arc([cx - 14, cy + 20, cx + 14, cy + 28], 0, 180, fill=WHITE, width=2)


def icon_mall(d, cx, cy, r):
    d.rectangle([cx - 20, cy - 12, cx + 20, cy + 16], fill=WHITE)
    for wy in (cy - 6, cy + 2):
        for wx in (cx - 15, cx - 5, cx + 5):
            d.rectangle([wx, wy, wx + 6, wy + 5], fill=NAVY)
    d.rectangle([cx - 22, cy + 16, cx + 22, cy + 19], fill=WHITE)
    starburst(d, cx + 16, cy - 16, 8, STAR)


def icon_thermo(d, cx, cy, r):
    d.rounded_rectangle([cx - 5, cy - 22, cx + 5, cy + 8], radius=5, fill=WHITE)
    d.ellipse([cx - 10, cy + 2, cx + 10, cy + 22], fill=WHITE)
    d.rectangle([cx - 2, cy - 14, cx + 2, cy + 10], fill=(176, 58, 46))
    d.ellipse([cx - 5, cy + 7, cx + 5, cy + 17], fill=(176, 58, 46))
    for ty in (cy - 16, cy - 8, cy, cy + 8):
        d.line([cx + 8, ty, cx + 13, ty], fill=WHITE, width=2)


def icon_frame(d, cx, cy, r):
    d.rectangle([cx - 21, cy - 15, cx + 21, cy + 15], outline=WHITE, width=3)
    d.polygon([(cx - 17, cy + 11), (cx - 4, cy - 6), (cx + 6, cy + 11)],
              fill=WHITE)
    d.ellipse([cx + 6, cy - 11, cx + 16, cy - 1], fill=STAR)
    d.polygon([(cx + 2, cy - 12), (cx - 4, cy + 2), (cx + 1, cy + 2),
               (cx - 2, cy + 12), (cx + 6, cy - 2), (cx + 1, cy - 2)],
              fill=STAR)


def icon_shield(d, cx, cy, r):
    d.polygon([(cx - 18, cy - 16), (cx + 18, cy - 16), (cx + 18, cy + 2),
               (cx, cy + 20), (cx - 18, cy + 2)], fill=WHITE)
    d.ellipse([cx - 11, cy - 8, cx + 11, cy + 8], outline=NAVY, width=2)
    d.ellipse([cx - 6, cy - 12, cx + 6, cy + 12], outline=NAVY, width=2)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=NAVY)


def icon_mountain(d, cx, cy, r):
    d.polygon([(cx - 22, cy + 16), (cx - 6, cy - 14), (cx + 8, cy + 16)],
              fill=WHITE)
    d.polygon([(cx - 2, cy + 16), (cx + 12, cy - 8), (cx + 22, cy + 16)],
              fill=WHITE)
    d.arc([cx - 22, cy + 18, cx + 22, cy + 26], 0, 180, fill=WHITE, width=2)


ICONS = [icon_tanker, icon_mall, icon_thermo, icon_frame, icon_shield,
         icon_mountain]


def draw_card(d, x0, y0, w, h, story, icon_fn):
    tag, accent, headline, fact, src = story
    d.rectangle([x0, y0, x0 + w - 1, y0 + h - 1], fill=CARD,
                outline=BORDER, width=1)
    d.rectangle([x0, y0, x0 + 6, y0 + h - 1], fill=accent)
    cx, cy = x0 + 48, y0 + 46
    d.ellipse([cx - 29, cy - 29, cx + 29, cy + 29], fill=accent)
    icon_fn(d, cx, cy, 29)
    d.text((x0 + 92, y0 + 36), tag, font=TAG_F, fill=accent)
    lines = wrap(headline, HEAD_F, w - 40)
    y = y0 + 90
    for ln in lines[:2]:
        d.text((x0 + 20, y), ln, font=HEAD_F, fill=INK)
        y += 34
    flines = wrap(fact, BODY_F, w - 40)
    y = y0 + 164
    for ln in flines[:2]:
        d.text((x0 + 20, y), ln, font=BODY_F, fill=BODY)
        y += 26
    d.text((x0 + 20, y0 + h - 34), "来源 " + src, font=SRC_F, fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # header
    d.rectangle([0, 0, W - 1, 149], fill=NAVY)
    text_center(d, W // 2, 26, "2026 年 12 月 3 日世界新闻", TITLE_F, WHITE)
    d.rectangle([W // 2 - 120, 100, W // 2 + 120, 102], fill=GOLD)
    text_center(d, W // 2, 112, "WORLD NEWS  ·  THURSDAY, 3 DECEMBER 2026",
                SUB_F, (189, 195, 199))
    # cards: 2 columns x 3 rows
    m, gap = 18, 14
    cw = (W - 2 * m - gap) // 2
    ch = (994 - 168 - 2 * gap) // 3
    for i, story in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = m + col * (cw + gap)
        y0 = 168 + row * (ch + gap)
        draw_card(d, x0, y0, cw, ch, story, ICONS[i])
    # footer
    text_center(d, W // 2, 1004,
                "Sources: Reuters · AP · AFP · CNN · Al Jazeera · Black Forest Labs · Élysée — Drawn with code, no photographs",
                FOOT_F, MUTED)
    img.save("entry.png", format="PNG")


if __name__ == "__main__":
    main()
