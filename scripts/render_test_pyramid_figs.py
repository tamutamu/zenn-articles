"""Figures for articles/ai-era-test-pyramid.md. Run from the repository root."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path("images/ai-era-test-pyramid")
FONT = "C:/Windows/Fonts/NotoSansJP-VF.ttf"
S = 2
W = 1560
H = 720

paper = "#FBFCFD"
white = "#FFFFFF"
ink = "#1C2A38"
muted = "#5B6B7C"
rule = "#B9C5CD"
light = "#EDF1F4"
teal = "#12766E"
teal_pale = "#E6F3F0"

TOP = 170
BASE = 560
HALF = 260


def font(size, weight):
    f = ImageFont.truetype(FONT, size * S)
    f.set_variation_by_axes([weight])
    return f


def txt(d, x, y, s, size=26, color=ink, anchor="mm", weight=440):
    d.text((int(x * S), int(y * S)), s, font=font(size, weight), fill=color, anchor=anchor)


def half_width(y):
    return HALF * (y - TOP) / (BASE - TOP)


def layer_edges(i):
    """Top and bottom y of layer i, counted from the apex (0) to the base (2)."""
    step = (BASE - TOP) / 3
    return TOP + step * i, TOP + step * (i + 1)


def pyramid(d, cx, layers):
    """layers: (label, fill, text color) from the apex down."""
    for i, (label, fill, color) in enumerate(layers):
        y1, y2 = layer_edges(i)
        pts = [
            (cx - half_width(y1), y1),
            (cx + half_width(y1), y1),
            (cx + half_width(y2), y2),
            (cx - half_width(y2), y2),
        ]
        d.polygon([(int(x * S), int(y * S)) for x, y in pts], fill=fill, outline=ink, width=2 * S)
        label_y = y1 + (y2 - y1) * (0.68 if i == 0 else 0.5)
        txt(d, cx, label_y, label, size=28 if i else 24, color=color, weight=660)


def bracket(d, x, y1, y2, color):
    pts = [(x, y1), (x + 14, y1), (x + 14, y2), (x, y2)]
    d.line([(int(a * S), int(b * S)) for a, b in pts], fill=color, width=3 * S)


def canvas(h):
    im = Image.new("RGB", (W * S, h * S), paper)
    return im, ImageDraw.Draw(im)


def save(im, name):
    OUT.mkdir(parents=True, exist_ok=True)
    im.resize((im.width // S, im.height // S), Image.Resampling.LANCZOS).save(OUT / name, optimize=True)


def box(d, x1, y1, x2, y2, fill=white, outline=ink, width=2, radius=10):
    d.rounded_rectangle((x1 * S, y1 * S, x2 * S, y2 * S), radius=radius * S, fill=fill,
                        outline=outline, width=width * S)


def arrow(d, points, color=muted):
    """Polyline of axis-aligned segments with a head on the last one."""
    d.line([(int(x * S), int(y * S)) for x, y in points], fill=color, width=3 * S)
    (x0, y0), (x1, y1) = points[-2], points[-1]
    dx = (x1 > x0) - (x1 < x0)
    dy = (y1 > y0) - (y1 < y0)
    head = [(x1, y1), (x1 - 14 * dx - 8 * dy, y1 - 14 * dy - 8 * dx), (x1 - 14 * dx + 8 * dy, y1 - 14 * dy + 8 * dx)]
    d.polygon([(int(x * S), int(y * S)) for x, y in head], fill=color)


def lines(d, x, y, rows, size=24, color=ink, weight=440, gap=36):
    top = y - gap * (len(rows) - 1) / 2
    for i, row in enumerate(rows):
        txt(d, x, top + gap * i, row, size=size, color=color, weight=weight)


def pyramid_fig():
    im, d = canvas(H)

    left, right = 300, 880

    txt(d, left, 70, "これまでのテストピラミッド", size=32, weight=660)
    txt(d, left, 118, "段の幅 ＝ テストの本数", size=26, weight=660)
    pyramid(d, left, [("E2E", white, ink), ("結合", white, ink), ("単体", light, ink)])

    txt(d, right, 70, "AI時代のテストピラミッド", size=32, color=teal, weight=660)
    txt(d, right, 118, "段の幅 ＝ 確かめる範囲の広さ", size=26, color=teal, weight=660)
    pyramid(d, right, [("単体", teal_pale, ink), ("結合", teal_pale, ink), ("E2E", teal, white)])

    ax = right + HALF + 30
    up_top, _ = layer_edges(0)
    _, up_bottom = layer_edges(1)
    base_top, base_bottom = layer_edges(2)

    bracket(d, ax, up_top + 6, up_bottom - 8, muted)
    mid = (up_top + up_bottom) / 2
    txt(d, ax + 34, mid - 51, "E2Eでは確かめにくいものを", size=24, anchor="lm")
    txt(d, ax + 34, mid - 17, "結合か単体に切り出す", size=24, anchor="lm")
    txt(d, ax + 34, mid + 22, "・組み合わせが多い条件", size=22, color=muted, anchor="lm")
    txt(d, ax + 34, mid + 52, "・画面から再現しにくい条件", size=22, color=muted, anchor="lm")

    bracket(d, ax, base_top + 8, base_bottom - 6, teal)
    mid = (base_top + base_bottom) / 2
    txt(d, ax + 34, mid - 34, "まずE2Eで、機能ごとに", size=22, color=teal, anchor="lm", weight=660)
    txt(d, ax + 34, mid, "うまくいく場合と", size=22, color=teal, anchor="lm", weight=660)
    txt(d, ax + 34, mid + 34, "主な失敗の場合を確かめる", size=22, color=teal, anchor="lm", weight=660)

    txt(d, (left + right) / 2, 640, "右の図の幅は本数ではない。本数の配分はシステムによって変わる", size=28, color=ink, weight=660)

    save(im, "pyramid.png")


def scope_fig():
    im, d = canvas(590)
    cols = [(300, "画面"), (600, "API"), (900, "判定・計算"), (1200, "DB")]
    cw = 270
    txt(d, 40, 105, "システム", size=24, color=muted, anchor="lm")
    for x, label in cols:
        box(d, x, 190, x + cw, 500, fill=light, outline=light, radius=0)
        box(d, x, 65, x + cw, 145)
        txt(d, x + cw / 2, 105, label, size=26, weight=660)

    rows = [
        (220, "単体", 900, 1170, "関数を直接呼ぶ", teal_pale, ink),
        (320, "結合", 600, 1470, "APIを直接呼び、DBまで通す", teal_pale, ink),
        (420, "E2E", 300, 1470, "画面を操作し、DBまで通す", teal, white),
    ]
    for y, name, x1, x2, label, fill, color in rows:
        txt(d, 40, y + 32, name, size=28, anchor="lm", weight=660)
        box(d, x1, y, x2, y + 64, fill=fill)
        txt(d, (x1 + x2) / 2, y + 32, label, size=24, color=color, weight=660 if fill == teal else 440)

    txt(d, W / 2, 548, "段の幅の意味の1つは、1つのテストが通る範囲", size=24, color=muted)
    save(im, "scope.png")


def flow_fig():
    im, d = canvas(690)
    box(d, 60, 50, 540, 130, fill=teal, outline=teal)
    txt(d, 300, 90, "確かめることを1つ取り上げる", size=26, color=white, weight=660)

    arrow(d, [(300, 130), (300, 200)])
    box(d, 60, 200, 540, 320, fill=light)
    lines(d, 300, 260, ["E2Eでは時間がかかりすぎるか、", "画面から再現しにくいか"])

    arrow(d, [(540, 260), (700, 260)])
    txt(d, 620, 236, "いいえ", size=22, color=muted)
    box(d, 700, 220, 1100, 300)
    txt(d, 900, 260, "E2Eで確かめる", size=26, weight=660)

    arrow(d, [(300, 320), (300, 400)])
    txt(d, 340, 360, "はい", size=22, color=muted)
    box(d, 60, 400, 540, 520, fill=light)
    lines(d, 300, 460, ["DBや複数のモジュールを", "通さないと確かめられないか"])

    arrow(d, [(540, 460), (700, 460)])
    txt(d, 620, 436, "はい", size=22, color=muted)
    box(d, 700, 420, 1100, 500, fill=teal_pale)
    txt(d, 900, 460, "結合テストに切り出す", size=26, weight=660)

    arrow(d, [(300, 520), (300, 610), (700, 610)])
    txt(d, 350, 566, "いいえ", size=22, color=muted)
    box(d, 700, 570, 1100, 650, fill=teal_pale)
    txt(d, 900, 610, "単体テストに切り出す", size=26, weight=660)

    d.line([(1100 * S, 610 * S), (1160 * S, 610 * S), (1160 * S, 460 * S)], fill=muted, width=3 * S)
    d.line([(1100 * S, 460 * S), (1160 * S, 460 * S)], fill=muted, width=3 * S)
    arrow(d, [(1160, 535), (1220, 535)])
    box(d, 1220, 475, 1500, 595, outline=teal, width=3)
    lines(d, 1360, 535, ["E2Eには", "代表のケースを残す"], color=teal, weight=660)
    save(im, "flow.png")


def cutout_fig():
    im, d = canvas(640)
    full = 1100
    per_second = full / 540
    label_x = 330

    def row(y, seconds, name, time, fill, outline, color):
        width = max(seconds * per_second, 8)
        box(d, 60, y, 60 + width, y + 60, fill=fill, outline=outline, radius=6 if width > 20 else 2)
        if width > 600:
            txt(d, 60 + width / 2, y + 30, name, size=24)
            txt(d, 60 + width + 30, y + 30, time, size=30, color=color, anchor="lm", weight=660)
        else:
            x = max(60 + width + 30, label_x)
            txt(d, x, y + 30, name, size=24, anchor="lm")
            txt(d, x + 330, y + 30, time, size=30, color=color, anchor="lm", weight=660)

    txt(d, 60, 60, "54通りをすべてE2Eで確かめる", size=28, anchor="lm", weight=660)
    row(95, 540, "E2E 54ケース（順に実行）", "9分", light, ink, ink)
    row(175, 135, "E2E 54ケース（4つ並列）", "約2分15秒", light, ink, ink)

    txt(d, 60, 320, "判定だけを単体テストに切り出す", size=28, color=teal, anchor="lm", weight=660)
    row(355, 50, "E2E 5ケース（順に実行）", "50秒", teal, teal, teal)
    row(435, 0.3, "単体 54ケース", "約0.3秒", teal_pale, teal, teal)

    txt(d, 60, 570, "E2Eは1ケース10秒と仮定した値。単体テストはサンプルコードで測った値。バーの長さは実行時間を表す",
        size=22, color=muted, anchor="lm")
    save(im, "cutout.png")


def badge(d, x, y, n):
    d.ellipse(((x - 20) * S, (y - 20) * S, (x + 20) * S, (y + 20) * S), fill=teal)
    txt(d, x, y - 1, str(n), size=22, color=white, weight=660)


def design_fig():
    im, d = canvas(560)
    box(d, 60, 80, 300, 170)
    txt(d, 180, 125, "画面", size=26, weight=660)
    box(d, 380, 80, 620, 170)
    txt(d, 500, 125, "API", size=26, weight=660)
    box(d, 700, 60, 1040, 300)
    txt(d, 870, 105, "業務処理", size=26, weight=660)
    box(d, 730, 150, 1010, 260, fill=teal_pale, outline=teal)
    lines(d, 870, 205, ["判定・計算", "入力から結果が決まる関数"], size=22, gap=34)
    box(d, 1140, 80, 1420, 170)
    txt(d, 1280, 125, "DB", size=26, weight=660)
    box(d, 1140, 215, 1420, 305, fill=light)
    txt(d, 1280, 260, "外部サービス", size=26, weight=660)

    arrow(d, [(300, 125), (380, 125)])
    arrow(d, [(620, 125), (700, 125)])
    arrow(d, [(1040, 125), (1140, 125)])
    arrow(d, [(1040, 260), (1140, 260)])

    badge(d, 730, 150, 1)
    badge(d, 1420, 80, 2)
    badge(d, 1420, 215, 3)

    notes = [
        (60, 1, "判定や計算を関数に分ける", "単体テストで直接呼び出せる"),
        (570, 2, "テストごとにデータを分ける", "E2Eを並列に実行できる"),
        (1080, 3, "外部サービスを差し替える", "外部の状態でE2Eが失敗しない"),
    ]
    for x, n, title, effect in notes:
        badge(d, x + 20, 420, n)
        txt(d, x + 56, 420, title, size=26, anchor="lm", weight=660)
        txt(d, x + 56, 468, effect, size=22, color=muted, anchor="lm")
    save(im, "design.png")


def premise_fig():
    im, d = canvas(630)
    groups = [
        (60, "AIに任せられる場面が増えた作業", teal, teal_pale,
         [("E2Eのテストコードを書く", "操作の手順と確認の処理をAIが書く"),
          ("画面の変更に合わせてE2Eを直す", "変わった操作の手順をAIが直す"),
          ("単体テストを書く", "E2Eより手間が小さかったぶん、変化も小さい")]),
        (810, "AIに任せても、なくならないこと", ink, light,
         [("E2Eの実行時間", "画面を操作してDBまで通すので時間がかかる"),
          ("E2Eの不安定さ", "待つタイミング、環境、データ、外部サービスで失敗する"),
          ("失敗の原因の調査", "AIが手伝えるが、調査そのものはなくならない")]),
    ]
    for x, title, color, fill, items in groups:
        txt(d, x, 70, title, size=30, color=color, anchor="lm", weight=660)
        for i, (name, note) in enumerate(items):
            y = 120 + i * 160
            box(d, x, y, x + 690, y + 130, fill=fill, outline=color)
            txt(d, x + 36, y + 46, name, size=28, anchor="lm", weight=660)
            txt(d, x + 36, y + 92, note, size=22, color=muted, anchor="lm")
    save(im, "premise.png")


def ratio_fig():
    im, d = canvas(600)
    rows = [
        (70, "条件の組み合わせが多いシステム", "本数はこれまでのテストピラミッドに近い形になる", 150, 1000),
        (330, "登録・参照・更新・削除が中心のシステム", "本数はE2Eのほうが多くなることもある", 520, 180),
    ]
    for y, title, result, e2e, unit in rows:
        txt(d, 60, y, title, size=28, anchor="lm", weight=660)
        txt(d, 60, y + 62, "単体", size=24, anchor="lm")
        box(d, 150, y + 36, 150 + unit, y + 88, fill=teal_pale, outline=teal, radius=6)
        txt(d, 60, y + 128, "E2E", size=24, anchor="lm")
        box(d, 150, y + 102, 150 + e2e, y + 154, fill=teal, outline=teal, radius=6)
        txt(d, 150, y + 190, result, size=22, color=muted, anchor="lm")
    txt(d, 1500, 570, "バーの長さは本数のイメージ", size=20, color=muted, anchor="rm")
    save(im, "ratio.png")


pyramid_fig()
scope_fig()
flow_fig()
cutout_fig()
design_fig()
premise_fig()
ratio_fig()

def cases_fig():
    im, d = canvas(420)
    for i, (op, yes, no) in enumerate([
        ("閲覧", "内容が見える", None),
        ("編集", "変更が残る", "元の内容が残る"),
        ("削除", "タスクが消える", "タスクが残る"),
    ]):
        x = 280 + 500 * i
        txt(d, x, 64, op, 40, weight=740)
        for j, result in enumerate([yes, no]):
            y = 170 + j * 130
            if result:
                box(d, x-222, y-52, x+222, y+52, teal if not j else teal_pale, teal)
                txt(d, x, y, ("許可   " if not j else "拒否   ") + result, 32, white if not j else teal, weight=650)
            else:
                txt(d, x, y, "全員が閲覧可", 30, muted)
    save(im, "cases.png")


def growth_fig():
    im, d = canvas(510)
    for i, states in enumerate([3, 4]):
        x = 510 + 680*i
        txt(d, x, 60, f"状態が{states}種類", 38, weight=700)
        for y, n in [(164, 5), (344, states*18)]:
            for k in range(n):
                a = x - 194 + (k % 18)*23 if n > 5 else x-46+k*23
                b = y - (35 if n > 5 else 0) + k//18*23
                color = "#BA501B" if k >= 54 else teal
                box(d, a-9, b-9, a+9, b+9, color, color, radius=4)
            txt(d, x, y+ (54 if n==5 else 98), str(n), 44, teal if n<72 else "#BA501B", weight=780)
    txt(d, 140, 180, "E2E", 38, weight=700)
    txt(d, 140, 360, "単体", 38, weight=700)
    for y in [180, 360]:
        arrow(d, [(770,y),(930,y)])
    save(im, "growth.png")


cases_fig()
growth_fig()

def coverage_fig():
    im, d = canvas(450)
    rows = [
        ("作成", "タイトルを入力して保存", "一覧に新しいタスクが並ぶ"),
        ("閲覧", "一覧からタスクを開く", "保存した内容が表示される"),
        ("編集", "担当者を変更して保存", "開き直しても新しい担当者"),
        ("削除", "削除を確定して再読み込み", "一覧からタスクが消える"),
    ]
    for x, label in [(140, "機能"), (565, "画面での操作"), (1200, "利用者が見る結果")]:
        txt(d, x, 46, label, 32, muted, weight=620)
    for i, (label, action, result) in enumerate(rows):
        y = 124 + i*89
        box(d, 45, y-38, 1515, y+38, teal_pale, teal_pale, radius=0)
        box(d, 45, y-38, 235, y+38, teal, teal, radius=0)
        txt(d, 140, y, label, 36, white, weight=690)
        txt(d, 565, y, action, 34)
        arrow(d, [(836,y), (900,y)], teal)
        txt(d, 1200, y, result, 34, weight=630)
    save(im, "coverage.png")


coverage_fig()
