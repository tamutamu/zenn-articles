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
    txt(d, 110, 566, "同じページを最新の内容に更新する", 24, teal, weight=600)
    txt(d, 110, 604, "変更の経緯はバージョン履歴に残る", 22, muted)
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
             (Y + 640, "タスクの一覧", "リストのボード表示")]
    for y, a, b in notes:
        line(d, [(X + PW, y), (nx - 14, y)], teal, 2)
        d.ellipse(((X + PW - 5) * S, (y - 5) * S, (X + PW + 5) * S, (y + 5) * S), fill=teal)
        bold(d, nx, y - 28, a, 23, teal)
        txt(d, nx, y + 6, b, 20, muted)
    save(im, "fig-home.png")

# ---------------------------------------------------------------- 4 architecture
if want("fig-arch.png"):
    im, d = canvas(720)
    # Microsoft 側
    rect(d, 30, 140, 200, 120, white, ink)
    bold(d, 130, 185, "Teams", 28, ink, "mm")
    txt(d, 130, 225, "投稿・会議", 19, muted, "mm")
    rect(d, 300, 140, 230, 120, white, ink)
    bold(d, 415, 185, "Azure Bot Service", 22, ink, "mm")
    txt(d, 415, 225, "Teams とボットの中継", 19, muted, "mm")

    # VPS
    rect(d, 590, 40, 570, 640, None, rule, 2)
    txt(d, 610, 56, "さくらのVPS (メモリ 1GB)", 21, muted)
    rect(d, 620, 140, 170, 120, white, ink)
    bold(d, 705, 180, "Caddy", 25, ink, "mm")
    txt(d, 705, 216, "HTTPS・証明書", 18, muted, "mm")
    rect(d, 830, 100, 310, 540, light, None)
    txt(d, 848, 112, "Node.js (1 プロセス)", 19, muted)
    rect(d, 850, 145, 270, 110, white, ink)
    bold(d, 985, 182, "Teams SDK", 24, ink, "mm")
    txt(d, 985, 220, "受信・カードの操作", 18, muted, "mm")
    rect(d, 850, 305, 270, 120, white, ink)
    bold(d, 985, 343, "SQLite", 24, ink, "mm")
    txt(d, 985, 380, "ジョブ・取り消し用の記録", 18, muted, "mm")
    rect(d, 850, 475, 270, 140, teal_pale, teal, 3)
    bold(d, 985, 515, "ワーカー", 25, teal, "mm")
    txt(d, 985, 553, "5 秒ごとにジョブを実行", 18, teal, "mm")
    txt(d, 985, 585, "AI とツールを呼ぶ", 18, teal, "mm")

    # 外部 API
    rect(d, 1230, 300, 300, 120, white, ink)
    bold(d, 1380, 340, "さくらのAI Engine", 24, ink, "mm")
    txt(d, 1380, 380, "文章・埋め込み・音声", 18, muted, "mm")
    rect(d, 1230, 470, 300, 150, white, ink)
    bold(d, 1380, 510, "Microsoft Graph", 24, ink, "mm")
    txt(d, 1380, 548, "SharePoint のリスト・ページ", 18, muted, "mm")
    txt(d, 1380, 578, "会議の文字起こし", 18, muted, "mm")

    arrow(d, [(230, 200), (300, 200)])
    arrow(d, [(530, 200), (620, 200)])
    txt(d, 575, 180, "HTTPS", 16, muted, "mm")
    arrow(d, [(790, 200), (850, 200)])
    arrow(d, [(985, 255), (985, 305)])
    txt(d, 1000, 280, "ジョブを積む", 17, muted, "lm")
    arrow(d, [(985, 425), (985, 475)])
    arrow(d, [(1120, 520), (1175, 520), (1175, 360), (1230, 360)], teal, 3)
    arrow(d, [(1120, 560), (1230, 560)], teal, 3)
    arrow(d, [(900, 615), (900, 665), (415, 665), (415, 260)], ink, 2, dash=(9, 6))
    txt(d, 440, 640, "カードを送る (Bot Service 経由)", 19, muted, "lm")
    arrow(d, [(300, 240), (230, 240)], ink, 2, dash=(9, 6))
    save(im, "fig-arch.png")

# ---------------------------------------------------------------- 5 agent and tools
if want("fig-guard.png"):
    im, d = canvas(560)
    rect(d, 70, 150, 330, 230, teal_pale, teal, 3, 14)
    rect(d, 187, 178, 96, 70, white, teal, 3, 12)
    d.ellipse((211 * S, 202 * S, 225 * S, 216 * S), fill=teal)
    d.ellipse((245 * S, 202 * S, 259 * S, 216 * S), fill=teal)
    line(d, [(215, 230), (255, 230)], teal, 3)
    bold(d, 235, 290, "AI (エージェント)", 26, teal, "mm")
    txt(d, 235, 332, "投稿を読んで、", 20, teal, "mm")
    txt(d, 235, 358, "使うツールを選ぶ", 20, teal, "mm")

    txt(d, 600, 60, "ツール", 22, muted)
    tools = ["ページを作る", "ページを更新する", "議事録に追記する", "勤怠を本人に確認する"]
    for i, s in enumerate(tools):
        y = 100 + i * 82
        rect(d, 600, y, 400, 64, white, ink)
        bold(d, 626, y + 32, s, 24, ink, "lm")
    arrow(d, [(400, 235), (592, 235)], ink, 3)
    bold(d, 496, 208, "呼び出す", 21, ink, "mm")

    rect(d, 1200, 180, 290, 170, white, ink)
    bold(d, 1345, 245, "SharePoint", 28, ink, "mm")
    txt(d, 1345, 290, "ページ・リスト", 20, muted, "mm")
    arrow(d, [(1000, 265), (1192, 265)], teal, 3)
    bold(d, 1096, 224, "内容を確認して", 20, teal, "mm")
    bold(d, 1096, 250, "反映する", 20, teal, "mm")

    arrow(d, [(800, 428), (800, 490), (235, 490), (235, 388)], amber, 3, dash=(10, 7))
    bold(d, 520, 462, "反映できないときは、理由を返す", 21, amber, "mm")
    txt(d, 520, 520, "AI は理由を読んで、呼び出しを直す", 20, muted, "mm")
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

    lane(70, "用件が明確な投稿", "「27日お休みください」",
         [(540, "投稿", "0 秒", ink), (700, "処理を始める", "5 秒", teal), (960, "確認カード", "数十秒", teal)],
         "すぐに処理する")
    line(d, [(70, 222), (1490, 222)], rule, dash=(8, 6))
    lane(280, "返信が来そうな投稿", "「誰か予約してもらえますか」",
         [(540, "投稿", "0 秒", ink), (700, "AI: 返信を待つ", "5 秒", amber), (1000, "「私がやります」", "返信", ink),
          (1330, "返信も含めて処理", "95 秒", teal)],
         "AI が必要と判断したときだけ、返信を 90 秒待つ")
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
    cells = [("タイトルを直す", "内容と合わなくなったタイトル"), ("1 ページにまとめる", "同じ話題の 2 ページ"),
             ("アーカイブする", "終わったイベントや契約"), ("元に戻す", "アーカイブした話題が再開した")]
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

# ---------------------------------------------------------------- before / after
def person(d, cx, cy, r, col):
    d.pieslice(((cx - 1.75 * r) * S, (cy + 1.2 * r) * S, (cx + 1.75 * r) * S, (cy + 4.6 * r) * S), 180, 360, fill=col)
    d.ellipse(((cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S), fill=col)


def check(d, x, y, col=teal, s=1.0):
    line(d, [(x, y + 9 * s), (x + 7 * s, y + 17 * s), (x + 20 * s, y)], col, 4)


def cross(d, x, y, col=amber, s=18):
    line(d, [(x, y), (x + s, y + s)], col, 4)
    line(d, [(x + s, y), (x, y + s)], col, 4)


POSTS = [("#7C8FA0", "佐藤さん、金曜までに", "見積書をお願いします"),
         ("#A3B1BD", "27日お休みください", None),
         ("#5F7385", "クラウドの契約を始めました。", "窓口は情報システム部です"),
         ("#8FA0AE", "会議室の予約、", "誰かお願いできますか")]


def scene(after):
    im, d = canvas(850)
    col = teal if after else amber
    bold(d, 70, 34, "After" if after else "Before", 44, col)
    bold(d, 230 if after else 250, 46, "AI業務マネージャーが自動で SharePoint に反映する" if after else "マネージャーが投稿を確認して、手動で SharePoint に反映する", 30)
    line(d, [(70, 104), (1490, 104)], ink)

    # chat
    rect(d, 70, 134, 540, 480, white, rule)
    txt(d, 94, 150, "Teams のチャット", 21, muted)
    for i, (c, a, b) in enumerate(POSTS):
        y = 196 + i * 102
        person(d, 116, y + 22, 15, c)
        rect(d, 160, y, 426, 86, light, None, radius=10)
        d.polygon([(160 * S, (y + 22) * S), (146 * S, (y + 30) * S), (160 * S, (y + 40) * S)], fill=light)
        if b:
            txt(d, 180, y + 10, a, 23)
            txt(d, 180, y + 44, b, 23)
        else:
            txt(d, 180, y + 27, a, 23)

    # the one in the middle
    if after:
        rect(d, 690, 270, 240, 210, teal_pale, teal, 3, 14)
        rect(d, 762, 304, 96, 70, white, teal, 3, 12)
        d.ellipse((786 * S, 328 * S, 800 * S, 342 * S), fill=teal)
        d.ellipse((820 * S, 328 * S, 834 * S, 342 * S), fill=teal)
        line(d, [(790, 356), (830, 356)], teal, 3)
        bold(d, 810, 410, "AI業務", 25, teal, "mm")
        bold(d, 810, 444, "マネージャー", 25, teal, "mm")
        txt(d, 810, 512, "すべての投稿を確認する", 20, teal, "mm", 600)
        txt(d, 810, 542, "24 時間動く", 20, teal, "mm", 600)
    else:
        person(d, 810, 300, 40, ink)
        rect(d, 720, 440, 180, 14, ink, None, radius=3)
        rect(d, 762, 392, 96, 50, white, ink, 3, 4)
        bold(d, 810, 494, "マネージャー", 26, ink, "mm")
        txt(d, 810, 530, "投稿を確認して、", 20, muted, "mm")
        txt(d, 810, 558, "手動で反映する", 20, muted, "mm")
    arrow(d, [(610, 374), (682, 374)], ink, 3)

    # sharepoint
    rect(d, 1010, 134, 480, 480, white, rule)
    txt(d, 1034, 150, "SharePoint", 21, muted)
    rows = [("タスク", "見積書を作る", "佐藤 ・ 12/18 (金)", True, ""),
            ("勤怠", "12/27 休み", "", True, ""),
            ("ページ", "クラウド契約", "窓口: 情報システム部", after, "反映漏れ"),
            ("タスク", "会議室を予約する", "", after, "見落とし")]
    for i, (k, a, b, ok, miss) in enumerate(rows):
        y = 196 + i * 102
        if ok:
            rect(d, 1034, y, 432, 86, white, rule)
            rect(d, 1034, y, 9, 86, teal, None, radius=0)
            txt(d, 1060, y + 10, k, 18, teal, weight=640)
            bold(d, 1060, y + 36, a, 24)
            if after and i == 3:
                txt(d, 1060, y + 66, "担当が決まっていないので、カードで確認", 16, amber, weight=600)
            elif b:
                txt(d, 1060, y + 66, b, 16, muted)
            check(d, 1420, y + 32)
            arrow(d, [(938, 374), (975, 374), (975, y + 43), (1026, y + 43)], teal if after else ink, 3 if after else 2)
        else:
            line(d, [(1034, y), (1466, y), (1466, y + 86), (1034, y + 86), (1034, y)], rule, 2, dash=(8, 6))
            txt(d, 1060, y + 10, k, 18, muted)
            txt(d, 1060, y + 36, a, 24, rule)
            bold(d, 1300, y + 30, miss, 24, amber)
            cross(d, 1424, y + 34)
            line(d, [(975, 374), (975, y + 43), (1000, y + 43)], amber, 2, dash=(6, 6))

    # the week
    line(d, [(70, 644), (1490, 644)], rule, 1)
    days = ["月", "火", "水", "木", "金"]
    for i, n in enumerate(days):
        x = 70 + i * 128
        off = (not after) and i == 2
        rect(d, x, 676, 112, 130, amber_pale if off else white, amber if off else rule, 2)
        txt(d, x + 56, 700, n, 22, amber if off else muted, "mm", 600)
        if off:
            bold(d, x + 56, 742, "休み", 24, amber, "mm")
            for j in range(3):
                rect(d, x + 22 + j * 8, 768 + j * 6, 54, 16, white, amber, 2, 5)
        else:
            check(d, x + 42, 740, teal, 1.4)
    if after:
        bold(d, 760, 692, "マネージャーが休みの日も反映される", 30, teal)
        txt(d, 760, 742, "マネージャーは、届いたカードの内容を確認し、", 23)
        txt(d, 760, 776, "誤りがあれば取り消すだけで済む。", 23)
        person(d, 1420, 700, 24, ink)
    else:
        bold(d, 760, 692, "手作業なので、反映漏れが起きる", 30, amber)
        txt(d, 760, 742, "忙しい日は反映を忘れることがある。マネージャーが", 23)
        txt(d, 760, 776, "休みの日は、投稿が整理されないまま残る。", 23)
    save(im, "fig-after.png" if after else "fig-before.png")


if want("fig-before.png"):
    scene(False)
if want("fig-after.png"):
    scene(True)

# ---------------------------------------------------------------- a day
if want("fig-day.png"):
    im, d = canvas(580, 1100)
    rows = [("毎朝 9:00", "今日やることを Teams に届ける"),
            ("投稿・会議のたび", "タスク・ページ・勤怠を SharePoint に反映する"),
            ("1 時間ごと", "SharePoint のホームを更新する"),
            ("1 日 1 回", "サイト全体を見直す"),
            ("毎週 金曜", "1 週間の振り返りを Teams に届ける")]
    line(d, [(330, 60), (330, 500)], rule, 3)
    for i, (w, a) in enumerate(rows):
        y = 60 + i * 110
        d.ellipse((308 * S, (y - 22) * S, 352 * S, (y + 22) * S), fill=teal)
        bold(d, 330, y - 1, str(i + 1), 26, white, "mm")
        bold(d, 286, y, w, 25, teal, "rm")
        bold(d, 386, y, a, 28, ink, "lm")
    save(im, "fig-day.png")


def teams_card(d, x, y, w, h, time):
    """A Teams message from the bot with an empty card; returns the card's inner origin."""
    rect(d, x, y, 44, 44, teal, None, radius=8)
    d.ellipse(((x + 11) * S, (y + 16) * S, (x + 19) * S, (y + 24) * S), fill=white)
    d.ellipse(((x + 25) * S, (y + 16) * S, (x + 33) * S, (y + 24) * S), fill=white)
    bold(d, x + 60, y + 8, "AI業務マネージャー", 22)
    txt(d, x + 290, y + 11, time, 19, muted)
    rect(d, x + 60, y + 54, w, h, white, rule, 2, 8)
    return x + 88, y + 78


def tiles(d, x, y, items, tw=200):
    for i, (label, n, col) in enumerate(items):
        tx = x + i * (tw + 16)
        rect(d, tx, y, tw, 96, amber_pale if col == amber else light, None)
        bold(d, tx + 20, y + 14, str(n), 38, col)
        txt(d, tx + 20 + 26 * len(str(n)) + 8, y + 32, "件", 20, col)
        txt(d, tx + 20, y + 64, label, 19, ink)


if want("fig-step1.png"):
    im, d = canvas(470, 1100)
    cx, cy = teams_card(d, 70, 40, 900, 330, "9:00")
    bold(d, cx, cy, "おはようございます。今日のブリーフィングです。", 24)
    tiles(d, cx, cy + 52, [("期限切れ", 1, amber), ("今日が期限", 2, ink), ("今週が期限", 3, ink)])
    txt(d, cx, cy + 172, "優先して進めるタスク", 19, muted)
    for i, s in enumerate(["見積書を作る (期限 12/18)", "会議室を予約する (担当未定)"]):
        txt(d, cx, cy + 204 + i * 38, f"{i + 1}.  {s}", 23)
    save(im, "fig-step1.png")

if want("fig-step5.png"):
    im, d = canvas(470, 1100)
    cx, cy = teams_card(d, 70, 40, 900, 330, "金曜")
    bold(d, cx, cy, "今週 (12/7〜12/11) の振り返りです。", 24)
    tiles(d, cx, cy + 52, [("完了", 5, teal), ("新規", 4, ink), ("期限切れ", 1, amber), ("来週が期限", 3, ink)], 190)
    txt(d, cx, cy + 172, "今週完了したタスク", 19, muted)
    for i, s in enumerate(["見積書を作る", "当番表を共有する"]):
        check(d, cx, cy + 210 + i * 38, teal, 0.9)
        txt(d, cx + 34, cy + 204 + i * 38, s, 23)
    save(im, "fig-step5.png")

if want("fig-step2.png"):
    im, d = canvas(560)
    txt(d, 250, 36, "Teams の投稿", 22, muted)
    txt(d, 1010, 36, "SharePoint", 22, muted)
    line(d, [(70, 74), (1490, 74)], ink)
    rows = [("依頼", ["佐藤さん、金曜までに", "見積書をお願いします"], "タスク", "見積書を作る", "佐藤 ・ 12/18 (金)"),
            ("共有", ["クラウドの契約を始めました。", "窓口は情報システム部です"], "ページ", "クラウド契約", "窓口: 情報システム部"),
            ("休みの連絡", ["27日お休みください"], "勤怠", "12/27 休み", "本人がカードで確認してから記録")]
    for i, (k, post, kind, a, b) in enumerate(rows):
        y = 104 + i * 148
        bold(d, 70, y + 42, k, 24, teal)
        rect(d, 250, y, 480, 112, light, None, radius=10)
        for j, s in enumerate(post):
            txt(d, 274, y + 56 - 19 * len(post) + 38 * j, s, 25)
        arrow(d, [(750, y + 56), (990, y + 56)], teal, 3)
        rect(d, 1010, y, 480, 112, white, rule)
        rect(d, 1010, y, 10, 112, teal, None, radius=0)
        txt(d, 1040, y + 14, kind, 19, teal, weight=640)
        bold(d, 1040, y + 42, a, 27)
        txt(d, 1040, y + 80, b, 19, muted)
    save(im, "fig-step2.png")
