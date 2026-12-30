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


def board(name, title, steps, new, tests, fresh):
    """The same progress board, redrawn at each point of the development."""
    start(470)
    label(600, 36, title, 34)
    label(270, 88, "できたもの", 26, gray)
    label(875, 88, "1本のE2Eテスト" if len(steps) == 3 else "今あるテスト", 26, gray)
    w = 420/len(steps)
    for c, step in enumerate(steps):
        x = 110+c*w
        label(x+w/2, 130, step, 28 if len(steps) == 3 else 21)
        for r in range(3):
            bg = teal if c in new else mint if c < min(new, default=99) else empty
            box(x+4, 156+r*96, w-8, 86, "", bg)
            if bg != empty:
                check(x+w/2, 199+r*96, white if bg == teal else teal)
    for r, layer in enumerate(["画面", "サーバー", "DB"]):
        label(58, 197+r*96, layer, 23)
    d.line([(2*552, 2*80), (2*552, 2*444)], "#C5CED7", 4)
    for i, t in enumerate(tests):
        on = i >= len(tests)-fresh
        box(572, 118+i*82, 606, 70, t, teal if on else mint, white if on else navy, 25)
    save(name)


three = ["申請", "承認", "確認"]
five = three+["差し戻し", "再申請"]
grow = ["社員が8万円を申請 →「申請中」", "課長が承認 →「承認済み」", "社員が確認 →「承認済み」"]
flows = ["E2E 基本　申請 → 承認 → 確認", "E2E 代替　申請 → 差し戻し → 再申請 → 承認", "E2E 例外　12万円は課長が承認できない"]
for i, title in enumerate(["申請ができた", "承認ができた", "確認ができた"]):
    board(f"board-{i+1}", title, three, [i], grow[:i+1], 1)
board("board-4", "差し戻しと上限超えができた", five, [3, 4], flows, 2)
board("board-5", "96通りを通した", five, [5], flows+["単体　承認ボタンの96通り"], 1)

# What a coverage figure does and does not tell
start(400)
label(600, 38, "行カバレッジ", 30, gray)
box(60, 70, 1080, 84, "", empty)
box(60, 70, 918, 84, "85%", teal, white, 42)
for x, head, body, bg, fg in [(60, "わかること", "85%の行が実行された", mint, teal),
                              (620, "わからないこと", "経費を申請して、承認されるか", pink, rust)]:
    label(x+260, 208, head, 28, gray)
    box(x, 240, 520, 120, body, bg, fg, 33)
save("coverage")

# Which test to write, by purpose
start(440)
for i, (q, a, bg, fg) in enumerate([
    ("利用者の仕事が、最後まで通るか", "E2Eテスト", teal, white),
    ("条件の組み合わせが多く、画面では試しきれない", "単体テスト", mint, teal),
    ("E2Eで確認でき、単体テストを足す理由もない", "単体は書かない", empty, gray),
]):
    y = 24+i*136
    box(30, y, 730, 112, q, white, navy, 31)
    label(795, y+54, "→", 40)
    box(830, y, 340, 112, a, bg, fg, 31)
save("purpose")

# What survives a rebuild
start(420)
for ox, title in [(30, "作り直す前"), (680, "作り直した後")]:
    after = ox > 30
    label(ox+245, 36, title, 32)
    box(ox, 70, 490, 92, "E2E　申請 → 承認 → 確認", teal, white, 32)
    box(ox, 180, 490, 92, "新しい中身" if after else "中身のコード", navy, white, 32)
    box(ox, 290, 490, 92, "書き直し" if after else "中身に密着した単体テスト", pink if after else mint, rust if after else navy, 32)
label(600, 114, "そのまま", 27, teal)
label(600, 152, "→", 40, teal)
save("rebuild")

# The pyramid read from the bottom, in the order the tests are written
start(600)
cx, top, bottom, half = 600, 14, 586, 560
for y0, y1, bg, fg, texts in [
    (14, 250, mint, navy, [(140, "③ 単体テスト", 31), (184, "条件を全部通す", 27), (224, "最後の砦", 31)]),
    (258, 416, "#2F8579", white, [(314, "② E2Eテスト", 34), (366, "枝分かれした流れを通す", 31)]),
    (424, 586, teal, white, [(480, "① E2Eテスト", 38), (536, "いちばん普通の流れを通す", 35)]),
]:
    a, b = [half*(y-top)/(bottom-top) for y in (y0, y1)]
    d.polygon([(2*(cx-a), 2*y0), (2*(cx+a), 2*y0), (2*(cx+b), 2*y1), (2*(cx-b), 2*y1)], bg)
    for y, t, n in texts:
        label(cx, y, t, n, fg, 2*half*(y-n/2-top)/(bottom-top))
save("pyramid")
