"""Illustrations for the test priority article. Run from repository root."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("images/e2e-first-v-model")
navy, teal, mint, rust, gray, paper = "#18304B", "#00695F", "#DBF3EB", "#AC421C", "#536679", "#F6F8FA"
white = "#FFFFFF"


def start(h):
    global im, d
    im = Image.new("RGB", (2400, h*2), paper)
    d = ImageDraw.Draw(im)


def label(x, y, s, n=32, c=navy, weight=640):
    f = ImageFont.truetype("C:/Windows/Fonts/NotoSansJP-VF.ttf", n*2)
    f.set_variation_by_axes([weight])
    bounds = d.textbbox((x*2, y*2), s, font=f, anchor="mm")
    assert min(bounds[:2]) >= 0 and bounds[2] < im.width and bounds[3] < im.height, s
    d.text((x*2, y*2), s, font=f, fill=c, anchor="mm")


def rect(x, y, w, h, color):
    d.rectangle((2*x, 2*y, 2*(x+w), 2*(y+h)), color)


def save(name):
    im.resize((1200, im.height//2), Image.Resampling.LANCZOS).save(out / (name+".png"))


start(540)
for pts, color in [([(600, 10), (275, 316), (925, 316)], mint),
                   ([(263, 327), (937, 327), (1140, 518), (60, 518)], teal)]:
    d.polygon([(x*2,y*2) for x,y in pts], color)
label(600, 133, "②", 40)
label(600, 197, "条件を網羅する", 38)
label(600, 257, "コンポーネントの自動テスト", 31)
label(600, 391, "① 重要な要件を確かめる", 48, white)
label(600, 461, "業務を通す E2E テスト", 38, white)
save("priority-order")

start(429)
for i, title in enumerate(["先に条件を網羅した場合", "先に重要な要件を確かめた場合"]):
    y = 50 + 202*i
    label(600, y, title, 36)
    steps = (["4通りを作成", "要件のずれを発見", "実装・E2Eを修正", "8通りに再編"],
             ["要件のずれを発見", "実装・E2Eを修正", "業務を再確認", "8通りを作成"])[i]
    for j,t in enumerate(steps):
        x = 20+j*300
        color = rust if "再編" in t else teal if "要件" in t else navy
        rect(x,y+42,260,91,color)
        label(x+130,y+85,t,28,white)
        if j<3:
            label(x+280,y+85,"→",32)
save("rework")

start(466)
for j,t in enumerate(["申請する","承認する","結果を確認"]):
    label(380+j*264,57,t,34)
for i,t in enumerate(["申請を実装","承認を実装","通知を実装"]):
    y=113+i*109
    label(123,y+40,t,31)
    for j,step in enumerate(["申請番号を取得","同じ申請を承認","申請者に通知"]):
        x=251+j*264
        rect(x,y,257,88,teal if j==i else mint if j<i else "#E6E9ED")
        label(x+128,y+41,step if j<=i else "…",30,white if j==i else navy)
    label(1110,y+40,"完成" if i==2 else "途中",33,teal if i==2 else gray)
save("extend")

start(417)
label(600,55,"本人が自分の申請を承認できるか",40)
for i,row in enumerate([["確認前","承認権限あり","承認できる"],["確認後","承認権限あり","本人は承認不可"]]):
    y=122+i*118
    label(137,y+42,row[0],36)
    rect(280,y,370,90,mint)
    label(465,y+42,row[1],36)
    label(715,y+42,"→",49)
    rect(775,y,392,90,navy if not i else teal)
    label(971,y+42,row[2],36,white)
label(600,378,"入力が同じでも、業務ルールが変われば期待結果が変わる",30,gray)
save("expectation")

start(453)
label(600,52,"承認の可否を決める 3 条件",39)
for i,(a,b,c) in enumerate([("承認権限","あり","なし"),("申請者との関係","本人","別人"),("申請の状態","審査中","処理済み")]):
    x=32+i*400
    label(x+166,137,a,33)
    for j,t in enumerate([b,c]):
        rect(x+172*j,183,162,80,mint)
        label(x+81+172*j,220,t,32,teal)
    if i<2:
        label(x+367,220,"×",42)
rect(32,310,1134,105,navy)
label(600,360,"2 × 2 × 2 ＝ 8 通りを部品に直接入力",41,white)
save("combinations")
