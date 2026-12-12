"""Figures for articles/teams-ai-task-manager-sakura.md (flat, two colors, no icons)."""
from math import atan2, cos, sin
from pathlib import Path
import sys

from PIL import Image, ImageDraw, ImageFont

OUT = Path("images/teams-ai-task-manager-sakura")
FONT = "C:/Windows/Fonts/NotoSansJP-VF.ttf"
S = 2
W = 1560

paper = "#FBFCFD"
white = "#FFFFFF"
ink = "#1C2A38"
muted = "#5B6B7C"
rule = "#B9C5CD"
light = "#EDF1F4"
teal = "#12766E"
teal_pale = "#E6F3F0"
amber = "#A8590B"
amber_pale = "#FBF1E2"

ONLY = set(sys.argv[1:])


def font(size, weight=440):
    f = ImageFont.truetype(FONT, size * S)
    f.set_variation_by_axes([weight])
    return f


def canvas(h, w=W):
    im = Image.new("RGB", (w * S, h * S), paper)
    return im, ImageDraw.Draw(im)


def txt(d, x, y, s, size=28, color=ink, anchor="lt", weight=440):
    d.text((int(x * S), int(y * S)), s, font=font(size, weight), fill=color, anchor=anchor)


def bold(d, x, y, s, size=28, color=ink, anchor="lt"):
    txt(d, x, y, s, size, color, anchor, 680)


def rect(d, x, y, w, h, fill=None, stroke=None, width=2, radius=6):
    d.rounded_rectangle((x * S, y * S, (x + w) * S, (y + h) * S), radius=radius * S, fill=fill,
                        outline=stroke, width=width * S if stroke else 0)


def line(d, pts, fill=rule, width=2, dash=None):
    pts = [(x * S, y * S) for x, y in pts]
    if not dash:
        d.line(pts, fill=fill, width=width * S, joint="curve")
        return
    for p, q in zip(pts, pts[1:]):
        L = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
        if not L:
            continue
        k, l = (q[0] - p[0]) / L, (q[1] - p[1]) / L
        a = 0
        while a < L:
            b = min(a + dash[0] * S, L)
            d.line((p[0] + a * k, p[1] + a * l, p[0] + b * k, p[1] + b * l), fill=fill, width=width * S)
            a = b + dash[1] * S


def arrow(d, pts, fill=ink, width=2, dash=None):
    line(d, pts, fill, width, dash)
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    a = atan2(y2 - y1, x2 - x1)
    L, H = 13, 6
    d.polygon([(x2 * S, y2 * S),
               ((x2 - L * cos(a) + H * sin(a)) * S, (y2 - L * sin(a) - H * cos(a)) * S),
               ((x2 - L * cos(a) - H * sin(a)) * S, (y2 - L * sin(a) + H * cos(a)) * S)], fill=fill)


def save(im, name):
    p = OUT / name
    im.resize((im.width // S, im.height // S), Image.Resampling.LANCZOS).save(p, optimize=True)
    print(p, p.stat().st_size)


def want(name):
    return not ONLY or name in ONLY


def bubble(d, x, y, w, who, lines, h=None):
    """A chat post: name line + message lines."""
    h = h or 52 + 38 * len(lines) + 14
    rect(d, x, y, w, h, white, rule)
    txt(d, x + 22, y + 14, who, 21, muted)
    for i, s in enumerate(lines):
        txt(d, x + 22, y + 48 + 38 * i, s, 27)
    return h


def page(d, x, y, w, h, title, rows, hot=()):
    """A SharePoint page: title bar + bullet rows. Rows in `hot` are highlighted."""
    rect(d, x, y, w, h, white, ink)
    rect(d, x, y, w, 58, ink, None)
    d.rectangle((x * S, (y + 30) * S, (x + w) * S, (y + 58) * S), fill=ink)
    bold(d, x + 22, y + 29, title, 25, white, "lm")
    txt(d, x + 22, y + 78, "最新の状況", 21, muted)
    for i, s in enumerate(rows):
        yy = y + 116 + 44 * i
        if i in hot:
            rect(d, x + 14, yy - 4, w - 28, 42, teal_pale, None, radius=4)
        d.ellipse(((x + 28) * S, (yy + 13) * S, (x + 36) * S, (yy + 21) * S), fill=teal if i in hot else ink)
        txt(d, x + 50, yy, s, 26, teal if i in hot else ink, weight=600 if i in hot else 440)


# ---------------------------------------------------------------- 1 overview
if want("fig-overview.png"):
    im, d = canvas(600)
    bold(d, 70, 40, "Teams", 30)
    txt(d, 70, 84, "いつも通りに書く・話す", 22, muted)
    bold(d, 1010, 40, "SharePoint", 30)
    txt(d, 1010, 84, "勝手に整っていく", 22, muted)
    line(d, [(70, 126), (500, 126)], ink)
    line(d, [(1010, 126), (1490, 126)], ink)

    posts = ["「佐藤さん、金曜までに\n　見積書をお願いします」", "「来月から、クラウドの\n　契約を始めました」", "「27日お休みください」"]
    ys = [156, 296, 436]
    for s, y in zip(posts, ys):
        rect(d, 70, y, 430, 112, white, rule)
        ls = s.split("\n")
        for i, t in enumerate(ls):
            txt(d, 92, y + 56 - 19 * len(ls) + 38 * i, t, 26)

    rect(d, 610, 250, 300, 200, teal_pale, teal, 3)
    bold(d, 760, 318, "AI業務", 34, teal, "mm")
    bold(d, 760, 364, "マネージャー", 34, teal, "mm")
    txt(d, 760, 414, "読む・判断する・整理する", 20, teal, "mm")
    for y in ys:
        arrow(d, [(500, y + 56), (555, y + 56), (555, 350), (604, 350)] if y != 296 else [(500, 350), (604, 350)])
        arrow(d, [(910, 350), (955, 350), (955, y + 56), (1004, y + 56)] if y != 296 else [(910, 350), (1004, 350)])

    outs = [("タスク", "見積書を作る", "佐藤 ・ 12/18 (金)"), ("ページ", "クラウド契約", "開始 2027年1月 ・ 窓口 …"), ("勤怠", "12/27 休み", "本人が確認して記録")]
    for (k, a, b), y in zip(outs, ys):
        rect(d, 1010, y, 480, 112, white, rule)
        rect(d, 1010, y, 10, 112, teal, None, radius=0)
        txt(d, 1040, y + 16, k, 20, teal, weight=600)
        bold(d, 1040, y + 44, a, 27)
        txt(d, 1040, y + 80, b, 20, muted)
    save(im, "fig-overview.png")

# ---------------------------------------------------------------- 2 page update
if want("fig-page-update.png"):
    im, d = canvas(690)
    txt(d, 70, 36, "Teams の投稿", 22, muted)
    txt(d, 800, 36, "SharePoint のページ", 22, muted)
    line(d, [(70, 74), (1490, 74)], ink)

    bold(d, 70, 100, "1", 30, teal)
    bubble(d, 110, 100, 560, "メンバーA", ["来月から、さくらのクラウドの契約を", "始めました。月額3万円、期間は1年、", "窓口は情報システム部です。"])
    arrow(d, [(670, 190), (790, 190)])
    txt(d, 730, 158, "約30秒", 19, muted, "mm")
    page(d, 800, 100, 690, 250, "さくらのクラウド契約（2027年1月開始）",
         ["開始: 2027年1月", "月額費用: 30,000円 ・ 契約期間: 1年", "窓口: 情報システム部"])

    line(d, [(70, 378), (1490, 378)], rule, dash=(8, 6))

    bold(d, 70, 410, "2", 30, teal)
    bubble(d, 110, 410, 560, "メンバーA", ["窓口ですが、来年から電算室に", "変わります。"])
    arrow(d, [(670, 480), (790, 480)])
    page(d, 800, 410, 690, 250, "さくらのクラウド契約（2027年1月開始）",
         ["開始: 2027年1月", "月額費用: 30,000円 ・ 契約期間: 1年", "窓口: 情報システム部 (2027年1月から 電算室)"], hot={2})
    txt(d, 110, 566, "同じページを書き直す。", 24, teal, weight=600)
    txt(d, 110, 604, "経緯はバージョン履歴に残る。", 22, muted)
    save(im, "fig-page-update.png")

# ---------------------------------------------------------------- 3 home
if want("fig-home.png"):
    im, d = canvas(900)
    X, Y, PW = 70, 40, 1060
    rect(d, X, Y, PW, 820, white, ink)
    # quick links
    names = ["ボード", "自分のタスク", "担当者別", "期限カレンダー", "勤怠", "ドキュメント"]
    tw = (PW - 60 - 5 * 14) / 6
    for i, n in enumerate(names):
        x = X + 30 + i * (tw + 14)
        rect(d, x, Y + 28, tw, 62, light, None)
        rect(d, x + 10, Y + 48, 22, 22, white, rule, 1, 4)
        txt(d, x + 40, Y + 59, n, 16, ink, "lm", 600)
    # main
    mx, my, mw = X + 30, Y + 122, 640
    bold(d, mx, my, "新着", 25)
    news = [("12/12", "さくらのクラウド契約（2027年1月開始）"), ("12/12", "インフラ定例会議 議事録"), ("12/11", "社内勉強会（1月）")]
    for i, (dt, t) in enumerate(news):
        yy = my + 46 + i * 40
        txt(d, mx, yy, dt, 20, muted)
        txt(d, mx + 72, yy - 2, t, 22, teal)
    line(d, [(mx, my + 178), (mx + mw, my + 178)], rule, 1)
    bold(d, mx, my + 198, "目的別", 25)
    groups = [("インフラ管理", ["さくらのクラウド契約", "インフラ定例会議 議事録"]), ("勉強会", ["社内勉強会（1月）"])]
    for i, (g, ps) in enumerate(groups):
        gx = mx + i * 330
        txt(d, gx, my + 244, g, 22, ink, weight=640)
        for j, p in enumerate(ps):
            txt(d, gx, my + 282 + j * 34, p, 20, teal)
    # rail
    rx, rw = X + 720, 310
    line(d, [(rx - 22, my), (rx - 22, my + 350)], rule, 1)
    bold(d, rx, my, "これからの予定", 25)
    ag = [("12/14 (月)", "休み: メンバーB"), ("12/16 (水)", "在宅: メンバーC"), ("12/18 (金)", "締切: 見積書を作る")]
    for i, (a, b) in enumerate(ag):
        yy = my + 46 + i * 62
        txt(d, rx, yy, a, 19, muted)
        txt(d, rx, yy + 26, b, 21)
    bold(d, rx, my + 244, "最近のファイル", 25)
    for j in range(3):
        rect(d, rx, my + 290 + j * 26, 22, 16, light, rule, 1, 2)
        rect(d, rx + 34, my + 293 + j * 26, 200 - j * 30, 10, light, None, radius=3)
    # tasks
    ty = Y + 498
    line(d, [(X + 30, ty - 16), (X + PW - 30, ty - 16)], rule, 1)
    bold(d, X + 30, ty, "チームのタスク", 25)
    txt(d, X + 230, ty + 5, "期限切れ 3 件 ・ 7 日以内 2 件 ・ 担当未定 4 件", 19, muted)
    cols = [("未着手", 3), ("作業中", 2), ("完了", 1)]
    cw = (PW - 60 - 2 * 16) / 3
    for i, (c, n) in enumerate(cols):
        cx = X + 30 + i * (cw + 16)
        rect(d, cx, ty + 50, cw, 246, light, None)
        txt(d, cx + 16, ty + 62, c, 20, ink, weight=600)
        for j in range(n):
            rect(d, cx + 12, ty + 102 + j * 62, cw - 24, 52, white, rule, 1, 4)
            rect(d, cx + 26, ty + 116 + j * 62, 190 - 20 * j, 9, rule, None, radius=3)
            rect(d, cx + 26, ty + 133 + j * 62, 100, 7, light, None, radius=3)

    # notes on the right
    nx = 1170
    notes = [(Y + 59, "よく使う入口", "標準のクイック リンク"),
             (Y + 190, "更新されたページ", "新しい順に 5 件"),
             (Y + 380, "AI が分類して", "見出しを付ける"),
             (Y + 640, "タスクの正本", "リストのボード表示")]
    for y, a, b in notes:
        line(d, [(X + PW, y), (nx - 14, y)], teal, 2)
        d.ellipse(((X + PW - 5) * S, (y - 5) * S, (X + PW + 5) * S, (y + 5) * S), fill=teal)
        bold(d, nx, y - 28, a, 23, teal)
        txt(d, nx, y + 6, b, 20, muted)
    save(im, "fig-home.png")

# ---------------------------------------------------------------- 4 architecture
if want("fig-arch.png"):
    im, d = canvas(560)
    rect(d, 70, 190, 250, 150, white, ink)
    bold(d, 195, 245, "Teams", 30, ink, "mm")
    txt(d, 195, 290, "チャネル・チャット・会議", 19, muted, "mm")

    rect(d, 430, 60, 620, 440, None, rule, 2)
    txt(d, 452, 76, "さくらのVPS (メモリ 1GB)", 21, muted)
    rect(d, 470, 190, 150, 150, white, ink)
    bold(d, 545, 250, "Caddy", 25, ink, "mm")
    txt(d, 545, 288, "HTTPS", 19, muted, "mm")
    rect(d, 700, 130, 310, 110, white, ink)
    bold(d, 855, 168, "Teams SDK サーバー", 24, ink, "mm")
    txt(d, 855, 206, "受信・カードの操作", 19, muted, "mm")
    rect(d, 700, 290, 310, 110, teal_pale, teal, 3)
    bold(d, 855, 328, "ワーカー", 25, teal, "mm")
    txt(d, 855, 366, "抽出・整理・通知・サイト運営", 19, teal, "mm")
    rect(d, 700, 428, 310, 50, light, None)
    txt(d, 855, 453, "SQLite (ジョブ・監査)", 20, ink, "mm")

    rect(d, 1170, 100, 320, 130, white, ink)
    bold(d, 1330, 144, "さくらのAI Engine", 25, ink, "mm")
    txt(d, 1330, 188, "文章・埋め込み・音声", 19, muted, "mm")
    rect(d, 1170, 330, 320, 130, white, ink)
    bold(d, 1330, 374, "SharePoint", 26, ink, "mm")
    txt(d, 1330, 418, "リスト・ページ・ホーム", 19, muted, "mm")

    arrow(d, [(320, 250), (470, 250)])
    txt(d, 380, 222, "投稿", 19, muted, "mm")
    arrow(d, [(620, 250), (660, 250), (660, 185), (700, 185)])
    arrow(d, [(855, 240), (855, 290)])
    arrow(d, [(1010, 325), (1090, 325), (1090, 165), (1170, 165)], teal, 3)
    arrow(d, [(1010, 365), (1090, 365), (1090, 395), (1170, 395)], teal, 3)
    arrow(d, [(700, 365), (660, 365), (660, 530), (195, 530), (195, 340)], ink, 2, dash=(9, 6))
    txt(d, 215, 506, "カードで知らせる", 19, muted, "lm")
    save(im, "fig-arch.png")

# ---------------------------------------------------------------- 5 guard
if want("fig-guard.png"):
    im, d = canvas(560)
    cols = [(70, "AI", "「こうしたい」を出す"), (560, "コード", "確かめてから実行する"), (1050, "結果", "")]
    for x, a, b in cols:
        bold(d, x, 40, a, 28, teal if a == "コード" else ink)
        txt(d, x + (70 if a == "AI" else 110), 46, b, 21, muted)
        line(d, [(x, 90), (x + 440, 90)], ink)

    rect(d, 70, 130, 380, 250, white, rule)
    txt(d, 94, 150, "操作の提案 (JSON)", 20, muted)
    for i, s in enumerate(["ページ: クラウド契約", "を書き直す", "根拠: 投稿 m2"]):
        txt(d, 94, 196 + i * 44, s, 26, ink, weight=600 if i < 2 else 440)
    txt(d, 94, 336, "SharePoint には触れない", 20, teal, weight=600)

    arrow(d, [(450, 255), (556, 255)])
    rect(d, 560, 130, 400, 250, teal_pale, teal, 3)
    checks = ["根拠の投稿は本当にあるか", "議事録を上書きしないか", "1 日の上限を超えないか"]
    for i, s in enumerate(checks):
        yy = 170 + i * 66
        rect(d, 586, yy, 30, 30, white, teal, 2, 4)
        line(d, [(592, yy + 15), (599, yy + 23), (610, yy + 8)], teal, 3)
        txt(d, 632, yy - 3, s, 24, teal, weight=560)

    outs = [(130, "通った", "実行して、カードで知らせる", "72 時間は取り消せる", teal),
            (262, "通らない", "捨てる", "何も書き換えない", muted),
            (394, "人が決めること", "カードで本人に聞く", "完了・勤怠・あいまいなタスク", amber)]
    for y, a, b, c, col in outs:
        rect(d, 1050, y, 440, 112, white, rule)
        rect(d, 1050, y, 10, 112, col, None, radius=0)
        txt(d, 1080, y + 14, a, 19, col, weight=640)
        bold(d, 1080, y + 42, b, 25)
        txt(d, 1080, y + 78, c, 19, muted)
    arrow(d, [(960, 200), (1046, 200)])
    arrow(d, [(960, 318), (1046, 318)])
    arrow(d, [(760, 380), (760, 450), (1046, 450)], amber)
    save(im, "fig-guard.png")

# ---------------------------------------------------------------- 6 wait
if want("fig-wait.png"):
    im, d = canvas(470)

    def lane(y, title, post, steps, note):
        bold(d, 70, y, title, 25)
        txt(d, 70, y + 40, post, 23, muted)
        line(d, [(520, y + 34), (1490, y + 34)], rule, 3)
        for x, lab, sub, col in steps:
            d.ellipse(((x - 9) * S, (y + 25) * S, (x + 9) * S, (y + 43) * S), fill=col)
            txt(d, x, y - 8, lab, 21, col, "mm", 600)
            txt(d, x, y + 66, sub, 19, muted, "mm")
        txt(d, 70, y + 84, note, 20, teal, weight=600)

    lane(70, "用件がはっきりしている", "「27日お休みください」",
         [(540, "投稿", "0 秒", ink), (700, "処理を始める", "5 秒", teal), (960, "確認カード", "数十秒", teal)],
         "待たずに処理する")
    line(d, [(70, 222), (1490, 222)], rule, dash=(8, 6))
    lane(280, "返事がありそう", "「誰か予約してもらえますか」",
         [(540, "投稿", "0 秒", ink), (700, "AI: 待つ", "5 秒", amber), (1000, "「私がやります」", "返事", ink),
          (1330, "返事も含めて抽出", "95 秒", teal)],
         "AI が「待つ」と判断したときだけ 90 秒待つ")
    line(d, [(700, 314), (1330, 314)], amber, 5)
    for x, col in [(700, amber), (1000, ink), (1330, teal)]:
        d.ellipse(((x - 9) * S, (305) * S, (x + 9) * S, (323) * S), fill=col)
    save(im, "fig-wait.png")

# ---------------------------------------------------------------- 7 precision
if want("fig-precision.png"):
    im, d = canvas(520)
    bold(d, 70, 36, "Precision (拾ったもののうち、本当にタスクだった割合)", 24)
    base, top = 440, 120
    x0 = 330
    for v in (0, 50, 100):
        y = base - v / 100 * (base - top)
        line(d, [(x0 - 20, y), (1490, y)], rule, 1)
        txt(d, x0 - 34, y, f"{v}%", 20, muted, "rm")
    bars = [("v1", "11/24", 79.4), ("v3", "11/29", 94.6), ("v4", "12/4", 96.4)]
    for i, (n, dt, v) in enumerate(bars):
        x = x0 + 80 + i * 360
        y = base - v / 100 * (base - top)
        d.rectangle((x * S, y * S, (x + 200) * S, base * S), fill=teal if i == 2 else "#8FA6B1")
        bold(d, x + 100, y + 34, f"{v}%", 32, white, "mm")
        txt(d, x + 100, base + 26, f"プロンプト {n}", 22, ink, "mm", 600)
        txt(d, x + 100, base + 56, dt, 19, muted, "mm")
    line(d, [(x0 - 20, base), (1490, base)], ink, 2)
    txt(d, 70, 150, "合成 65 例", 22, muted)
    txt(d, 70, 186, "チャット 50", 20, muted)
    txt(d, 70, 216, "会議 15", 20, muted)
    txt(d, 70, 290, "Recall は", 20, muted)
    txt(d, 70, 320, "98% → 100%", 22, ink, weight=600)
    save(im, "fig-precision.png")

# ---------------------------------------------------------------- 8 models
if want("fig-models.png"):
    im, d = canvas(610)
    rows = [("gpt-oss-120b", "文章を読む・書く",
             ["タスクを拾う", "日付や期間を読む", "Bot への質問を読む", "ページを書き直す", "ホームを分類する", "サイトを見直す", "ファイルを振り分ける", "朝の要約を書く"]),
            ("multilingual-e5-large", "意味の近さを測る", ["言い換えの重複を見つける"]),
            ("whisper-large-v3-turbo", "音声を文字にする", ["対面・電話の会議の録音を取り込む"])]
    y = 50
    for n, role, uses in rows:
        h = 250 if len(uses) > 1 else 100
        rect(d, 70, y, 430, h, teal_pale if len(uses) > 1 else white, teal if len(uses) > 1 else ink, 3 if len(uses) > 1 else 2)
        bold(d, 96, y + 22, n, 25, teal if len(uses) > 1 else ink)
        txt(d, 96, y + 60, role, 20, muted)
        arrow(d, [(500, y + h / 2), (600, y + h / 2)])
        if len(uses) > 1:
            for i, u in enumerate(uses):
                cx = 610 + (i % 2) * 440
                cy = y + (i // 2) * 64
                rect(d, cx, cy, 420, 52, white, rule)
                txt(d, cx + 22, cy + 26, u, 23, ink, "lm")
        else:
            rect(d, 610, y + 24, 860, 52, white, rule)
            txt(d, 632, y + 50, uses[0], 23, ink, "lm")
        y += h + 30
    save(im, "fig-models.png")

# ---------------------------------------------------------------- 9 review
if want("fig-review.png"):
    im, d = canvas(360)

    def doc(x, y, col=ink, fill=white, w=70, h=88):
        rect(d, x, y, w, h, fill, col, 2, 4)
        for i in range(3):
            rect(d, x + 12, y + 20 + i * 18, w - 24 - (14 if i == 2 else 0), 6, col if fill == white else rule, None, radius=2)

    def tray(x, y):
        line(d, [(x, y + 30), (x, y + 88), (x + 100, y + 88), (x + 100, y + 30)], muted, 3)
        txt(d, x + 50, y + 108, "アーカイブ", 17, muted, "mm")

    cw = 355
    cells = [("名前を直す", "中身と合わなくなったタイトル"), ("まとめる", "同じ話題の 2 ページ"),
             ("しまう", "済んだイベント・終わった契約"), ("戻す", "しまった話題がまた動いた")]
    for i, (a, b) in enumerate(cells):
        x = 70 + i * cw
        if i:
            line(d, [(x - 18, 40), (x - 18, 320)], rule, 1)
        bold(d, x, 40, a, 27, teal)
        txt(d, x, 84, b, 18, muted)
        cy = 190
        if i == 0:
            doc(x, cy)
            rect(d, x, cy - 30, 70, 14, rule, None, radius=3)
            arrow(d, [(x + 96, cy + 44), (x + 176, cy + 44)])
            doc(x + 200, cy, teal)
            rect(d, x + 200, cy - 30, 110, 14, teal, None, radius=3)
        elif i == 1:
            doc(x, cy - 30)
            doc(x + 30, cy + 20)
            arrow(d, [(x + 126, cy + 44), (x + 196, cy + 44)])
            doc(x + 220, cy, teal)
        elif i == 2:
            doc(x, cy)
            arrow(d, [(x + 96, cy + 44), (x + 176, cy + 44)])
            tray(x + 200, cy)
            doc(x + 215, cy + 10, muted, light, 70, 70)
        else:
            tray(x, cy)
            arrow(d, [(x + 126, cy + 44), (x + 196, cy + 44)])
            doc(x + 220, cy, teal)
    save(im, "fig-review.png")

# ---------------------------------------------------------------- 10 deploy
if want("fig-vps.png"):
    im, d = canvas(480)
    rect(d, 70, 150, 300, 150, white, ink)
    bold(d, 220, 200, "手元の PC", 26, ink, "mm")
    txt(d, 220, 246, "Ansible で 1 コマンド", 20, muted, "mm")
    arrow(d, [(370, 225), (500, 225)])

    rect(d, 510, 50, 980, 390, None, rule, 2)
    txt(d, 532, 66, "さくらのVPS", 21, muted)
    rels = [("前のリリース", False), ("新しいリリース", True)]
    for i, (n, cur) in enumerate(rels):
        y = 120 + i * 130
        rect(d, 560, y, 300, 90, teal_pale if cur else white, teal if cur else rule, 3 if cur else 2)
        txt(d, 710, y + 45, n, 24, teal if cur else muted, "mm", 640 if cur else 440)
    rect(d, 1000, 150, 200, 150, white, ink)
    bold(d, 1100, 200, "実行中", 25, ink, "mm")
    txt(d, 1100, 246, "systemd で常駐", 19, muted, "mm")
    arrow(d, [(1000, 260), (930, 260), (930, 295), (866, 295)], teal, 3)
    arrow(d, [(1000, 190), (930, 190), (930, 165), (866, 165)], muted, 2, dash=(8, 6))
    txt(d, 1232, 176, "起動を確認できたら", 20, teal, weight=600)
    txt(d, 1232, 208, "新しいほうに切り替え", 20, teal, weight=600)
    txt(d, 1232, 256, "確認できなければ", 20, muted)
    txt(d, 1232, 288, "前のリリースに戻す", 20, muted)
    line(d, [(560, 374), (1450, 374)], rule, 1)
    txt(d, 560, 392, "毎日 3:30 に SQLite をバックアップ ・ 会話の本文は 24 時間で消す", 20, muted)
    save(im, "fig-vps.png")

# ---------------------------------------------------------------- 11 line
if want("fig-line.png"):
    im, d = canvas(420)
    cols = [("AI に任せる", ink, white, rule, ["言葉の解釈", "構成の判断", "情報の整理"]),
            ("コードがやる", teal, teal_pale, teal, ["検証", "実行", "取り消し"]),
            ("人が決める", amber, amber_pale, amber, ["完了にするか", "勤怠に記録するか", "あいまいなタスク"])]
    for i, (t, col, fill, st, items) in enumerate(cols):
        x = 70 + i * 490
        rect(d, x, 50, 440, 320, fill, st, 3 if i else 2)
        bold(d, x + 220, 100, t, 30, col, "mm")
        line(d, [(x + 40, 140), (x + 400, 140)], st, 1)
        for j, s in enumerate(items):
            txt(d, x + 220, 190 + j * 58, s, 26, ink, "mm")
        if i < 2:
            arrow(d, [(x + 444, 210), (x + 486, 210)])
    save(im, "fig-line.png")
