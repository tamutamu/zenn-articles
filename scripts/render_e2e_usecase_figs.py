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


# One E2E test grows with each feature
start(450)
label(150, 45, "できた機能", 28, gray)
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
