"""Figures for articles/e2e-first-v-model.md. Run from the repository root."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("images/e2e-first-v-model")
navy, teal, mint, gray, paper, white = "#18304B", "#00695F", "#DBF3EB", "#536679", "#F6F8FA", "#FFFFFF"
empty = "#E4E9EE"


def start(h):
    global im, d
    im = Image.new("RGB", (2400, h*2), paper)
    d = ImageDraw.Draw(im)


def label(x, y, s, n=32, c=navy, room=None):
    f = ImageFont.truetype("C:/Windows/Fonts/NotoSansJP-VF.ttf", n*2)
    f.set_variation_by_axes([640])
    b = d.textbbox((x*2, y*2), s, font=f, anchor="mm")
    assert b[0] >= 0 and b[2] <= im.width and (room is None or b[2]-b[0] <= room*2), s
    d.text((x*2, y*2), s, font=f, fill=c, anchor="mm")


def box(x, y, w, h, s, bg, fg=navy, n=32):
    d.rounded_rectangle((2*x, 2*y, 2*(x+w), 2*(y+h)), 16, bg)
    if s:
        label(x+w/2, y+h/2-2, s, n, fg, w-16)


def save(name):
    im.resize((1200, im.height//2), Image.Resampling.LANCZOS).save(out / (name+".png"))


# One E2E test grows with each step
start(450)
label(150, 45, "できたステップ", 28, gray)
label(740, 45, "同じ一本のE2Eテスト", 28, gray)
steps = ["申請する", "課長が承認する", "結果を見る"]
for r, name in enumerate(["① 申請", "② 承認", "③ 結果の確認"]):
    y = 84+r*118
    label(150, y+44, name, 32)
    for c, s in enumerate(steps):
        x = 310+c*292
        box(x, y, 276, 88, s if c <= r else "", teal if c == r else mint if c < r else empty,
            white if c == r else navy)
save("usecase-grow")

# Two behaviours for E2E, 96 combinations for the component
start(560)
for i, (a, n, b) in enumerate([
    ("申請の状態", "4", "下書き・申請中・差し戻し・承認済み"),
    ("見ている人の役職", "4", "一般・課長・部長・役員"),
    ("自分の申請か", "2", "自分・他人"),
    ("金額", "3", "10万円以下・10万円超〜50万円・50万円超"),
]):
    y = 24+i*74
    d.rounded_rectangle((80, 2*y, 2320, 2*(y+62)), 12, white)
    label(190, y+29, a, 28)
    label(430, y+29, n+"通り", 32, teal)
    label(820, y+29, b, 28, gray)
box(40, 340, 550, 180, "", teal)
label(315, 398, "① 振る舞い 2通り（活性・非活性）", 31, white, 534)
label(315, 460, "E2Eテスト", 29, white)
box(610, 340, 550, 180, "", mint)
label(885, 398, "② 条件 4×4×2×3＝96通り", 31, navy, 534)
label(885, 460, "コンポーネントの自動テスト", 29, teal)
save("usecase-96")

rust, pink = "#AC421C", "#FBE6DE"


def person(x, y, color, name):
    d.ellipse((2*(x-24), 2*(y-24), 2*(x+24), 2*(y+24)), color)
    d.pieslice((2*(x-44), 2*(y+30), 2*(x+44), 2*(y+118)), 180, 360, color)
    label(x, y+100, name, 28)


def check(x, y, color=teal):
    d.line([(2*(x-14), 2*y), (2*(x-3), 2*(y+12)), (2*(x+17), 2*(y-14))], color, 14, joint="curve")


def screen(x, y, w, h, title):
    """Browser-like window; content starts 62px below the top."""
    d.rounded_rectangle((2*x, 2*y, 2*(x+w), 2*(y+h)), 20, white, "#BCC8D2", 4)
    d.rounded_rectangle((2*x, 2*y, 2*(x+w), 2*(y+50)), 20, navy)
    d.rectangle((2*x, 2*(y+30), 2*(x+w), 2*(y+50)), navy)
    label(x+w/2, y+23, title, 25, white, w-20)


def button(x, y, w, s, on=True):
    box(x, y, w, 62, s, teal if on else empty, white if on else "#8693A0", 30)


# Every part passes, yet the applicant never sees the result
start(430)
label(260, 45, "単体テスト", 30, gray)
for i, s in enumerate(["金額の入力チェック", "承認できるかの判定", "申請一覧の表示"]):
    box(50, 84+i*106, 420, 84, "", mint)
    label(232, 124+i*106, s, 30)
    check(430, 126+i*106)
label(530, 228, "→", 50)
label(800, 45, "通しで使うと", 30, gray)
screen(600, 84, 400, 296, "社員の画面")
label(800, 180, "大阪出張", 34)
label(800, 230, "80,000円", 30, gray)
box(660, 278, 280, 68, "申請中", pink, rust, 34)
person(1100, 180, navy, "社員")
label(1100, 335, "承認された", 26, rust)
label(1100, 370, "はずなのに", 26, rust)
save("usecase-gap")

# The use case as three screens
start(500)
for i, (who, color, title, status) in enumerate([
    ("社員", navy, "① 申請", None), ("課長", teal, "② 承認", None), ("社員", navy, "③ 結果の確認", "承認済み"),
]):
    x = 30+i*400
    person(x+170, 42, color, who)
    screen(x, 174, 340, 296, title)
    label(x+170, 270, "大阪出張", 34)
    label(x+170, 322, "80,000円", 30, gray)
    if status:
        box(x+50, 372, 240, 66, status, mint, teal, 32)
    else:
        button(x+50, 372, 240, ["申請する", "承認する"][i])
    if i < 2:
        label(x+370, 322, "→", 44)
save("usecase-story")

# Same screen, two behaviours
start(400)
for x, name, yen, on in [(40, "大阪出張", "80,000円", True), (620, "展示会の出展", "120,000円", False)]:
    screen(x, 24, 540, 270, "課長の画面")
    label(x+270, 116, name, 36)
    label(x+270, 168, yen, 32, gray)
    button(x+130, 208, 280, "承認する", on)
    label(x+270, 345, "活性　上限の10万円以内" if on else "非活性　上限の10万円を超える", 31, teal if on else rust)
save("usecase-button")

# All 96 combinations, one cell each
LIMIT = {"一般": 0, "課長": 1, "部長": 2, "役員": 3}
start(760)
count = active = 0
for b, status in enumerate(["下書き", "申請中", "差し戻し", "承認済み"]):
    ox, oy = 30+(b % 2)*580, 20+(b//2)*335
    label(ox+325, oy+20, status, 30, teal if status == "申請中" else navy)
    label(ox+202, oy+62, "自分の申請", 23, gray)
    label(ox+442, oy+62, "他人の申請", 23, gray)
    for r, role in enumerate(LIMIT):
        y = oy+86+r*54
        label(ox+42, y+22, role, 25)
        for c in range(6):
            on = status == "申請中" and c >= 3 and c-3 < LIMIT[role]
            x = ox+88+c*76+(12 if c >= 3 else 0)
            d.rounded_rectangle((2*x, 2*y, 2*(x+68), 2*(y+46)), 10, teal if on else empty)
            count += 1
            active += on
assert (count, active) == (96, 6)
d.rounded_rectangle((2*250, 2*708, 2*290, 2*736), 8, teal)
label(385, 720, "活性 6通り", 27)
d.rounded_rectangle((2*560, 2*708, 2*600, 2*736), 8, empty)
label(712, 720, "非活性 90通り", 27)
save("usecase-grid")

# Which test grows after a change
start(470)
for i, (a, b, bh, on2, t1, t2) in enumerate([
    ("役職に「本部長」が", "加わる", "振る舞いは同じ", False, "コンポーネントの", "自動テストを増やす"),
    ("上限を超えたら", "部長へ回せる", "振る舞いが増える", True, "E2Eテストも", "増やす"),
]):
    y = 20+i*225
    d.rounded_rectangle((60, 2*y, 2340, 2*(y+205)), 16, white)
    label(205, y+78, a, 30)
    label(205, y+124, b, 30)
    label(395, y+100, "→", 42)
    label(600, y+32, bh, 28, rust if on2 else gray)
    if on2:
        button(450, y+62, 300, "承認する", False)
        button(450, y+132, 300, "部長へ回す")
    else:
        button(450, y+62, 300, "承認する")
        button(450, y+132, 300, "承認する", False)
    label(805, y+100, "→", 42)
    box(850, y+43, 300, 120, "", teal if on2 else mint)
    label(1000, y+80, t1, 29, white if on2 else navy, 290)
    label(1000, y+122, t2, 29, white if on2 else navy, 290)
save("usecase-change")

# People decide, AI builds
start(400)
person(180, 48, navy, "人が決める")
d.rounded_rectangle((2*910, 2*20, 2*1010, 2*96), 24, teal)
for x in (938, 982):
    d.ellipse((2*(x-8), 2*50, 2*(x+8), 2*66), white)
d.line([(2*960, 2*20), (2*960, 2*6)], teal, 8)
label(960, 148, "AIが作る", 28)
for i, (a, b) in enumerate([("要件・ユースケース", "ステップの実装"), ("振る舞い", "E2Eテストの続き"), ("業務ルール", "96通りの自動テスト")]):
    y = 184+i*70
    box(30, y, 480, 58, a, white, navy, 30)
    label(600, y+27, "→", 40)
    box(690, y, 480, 58, b, mint, teal, 30)
save("usecase-ai")

# Development flow for one use case, with the expense example
start(520)
label(490, 32, "作るもの", 27, gray)
label(985, 32, "テスト", 27, gray)
for i, (name, make, test, bg, fg) in enumerate([
    ("基本", ["申請 → 承認 → 結果の確認", "1ステップずつ作る"], ["1本のE2Eを", "伸ばしていく"], teal, white),
    ("代替・例外", ["差し戻し、上限超え", "1つずつ作る"], ["別のE2Eを", "1本ずつ足す"], teal, white),
    ("条件", ["承認ボタンの96通り", "誤りがあれば直す"], ["単体テストで", "全部通す"], mint, teal),
]):
    y = 62+i*152
    label(105, y+36, f"手順{i+1}", 36)
    label(105, y+86, name, 28, gray)
    box(215, y, 550, 124, "", white)
    label(490, y+40, make[0], 33)
    label(490, y+88, make[1], 26, gray)
    label(800, y+62, "→", 38)
    box(835, y, 330, 124, "", bg)
    label(1000, y+38, test[0], 31, fg)
    label(1000, y+84, test[1], 31, fg)
save("usecase-flow")

# Horizontal layers versus vertical steps
start(500)
for ox, title, result, vertical in [(20, "層で分けて作る", "E2Eを1段も伸ばせない", False),
                                    (620, "ステップで分けて作る", "E2Eを1段伸ばせる", True)]:
    label(ox+280, 34, title, 32)
    for c, s in enumerate(["申請", "承認", "結果の確認"]):
        label(ox+202+c*150, 88, s, 26, gray)
    for r, layer in enumerate(["画面", "バックエンド", "保存"]):
        y = 116+r*96
        label(ox+60, y+40, layer, 20 if len(layer) > 4 else 26, navy, 124)
        for c in range(3):
            on = c == 0 if vertical else r == 0
            box(ox+132+c*150, y, 140, 82, "作った" if on else "", teal if on else empty, white, 27)
    label(ox+280, 450, result, 33, teal if vertical else rust)
save("usecase-slice")

# Basic, alternative and exception flows
start(420)
for r, (name, note, flow) in enumerate([
    ("基本フロー", "8万円", ["申請", "承認", "結果の確認"]),
    ("代替フロー", "8万円", ["申請", "差し戻し", "再申請", "承認", "結果の確認"]),
    ("例外フロー", "12万円", ["申請", "課長は承認できない"]),
]):
    y = 24+r*132
    label(120, y+32, name, 32, rust if r == 2 else navy)
    label(120, y+74, note, 26, gray)
    x = 240
    for i, s in enumerate(flow):
        w = 330 if len(s) > 6 else 156
        new = r > 0 and s not in ("申請", "承認", "結果の確認")
        box(x, y+8, w, 84, s, teal if r == 0 else (pink if r == 2 else navy) if new else mint,
            white if r == 0 or (new and r == 1) else rust if new else navy, 27)
        x += w
        if i < len(flow)-1:
            label(x+18, y+48, "→", 28)
            x += 36
save("usecase-branch")

# How the E2E tests are used after development
start(400)
for ox, title, on, note in [(20, "変更したとき", 3, "既存の流れが壊れていないか"), (620, "デプロイした直後", 1, "その環境で動くか")]:
    label(ox+280, 34, title, 34)
    for i, s in enumerate(["重要な基本フロー", "ほかの基本フロー", "代替・例外フロー"]):
        go = i < on
        box(ox+50, 70+i*82, 460, 68, s, teal if go else empty, white if go else "#8693A0", 30)
    label(ox+280, 350, note, 29, gray)
save("usecase-after")
