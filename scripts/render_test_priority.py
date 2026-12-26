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
label(600, 391, "① 振る舞いを網羅する", 48, white)
label(600, 461, "重要な要件を確かめる E2E テスト", 38, white)
save("priority-order")

def button(x,y,text,bg=teal,fg=white):
    d.rounded_rectangle((2*x,2*y,2*(x+440),2*(y+80)),18,bg)
    label(x+220,y+37,text,36,fg)


def product(x, available, notify=False):
    rect(x,24,554,420 if notify else 319,white)
    # A small two-tone mug
    d.ellipse(((x+122)*2,144,(x+193)*2,280),outline=navy,width=16)
    d.rounded_rectangle(((x+48)*2,110,(x+151)*2,318),28,teal)
    rect(x+48,55,103,35,teal)
    rect(x+48,87,103,12,mint)
    label(x+367,81,"マグカップ",40)
    label(x+367,142,"1,200円",34,gray)
    label(x+277,208,"在庫あり" if available else "在庫切れ",32,teal if available else rust)
    button(x+57,246,"購入する",teal if available else "#E1E6EC",white if available else gray)
    if notify:
        button(x+57,346,"再入荷を知らせる",navy)


start(370)
product(28,True)
product(618,False)
save("buy")

start(315)
for i,row in enumerate([["在庫あり","購入して注文確定","注文履歴に残る"],["在庫切れ","ボタンが押せない","注文に進めない"]]):
    for j,t in enumerate(row):
        x,y=21+j*402,42+i*127
        rect(x,y,350,94,[navy,white,mint][j])
        label(x+175,y+44,t,35,[white,navy,teal][j])
        if j<2:
            label(x+375,y+44,"→",40)
save("checkout")

start(610)
for x,t in zip([160,440,735,1030],["在庫あり","販売期間内","購入上限内","購入ボタン"]):
    label(x,43,t,36)
for i in range(8):
    y=85+i*64
    rect(22,y,1156,61,mint if not i else white if i%2 else "#E9EEF3")
    for j,x in enumerate([160,440,735]):
        flag=not (i & (4>>j))
        label(x,y+28,"はい" if flag else "いいえ",32,navy if flag else rust)
    label(1030,y+28,"押せる" if not i else "押せない",32,teal if not i else gray)
save("eight-cases")

start(354)
label(600,50,"販売期間のチェックが抜けたら？",40)
for i,(a,b) in enumerate([("期間内・在庫あり","押せる"),("期間内・在庫切れ","押せない"),("期間外・在庫あり","押せてしまう")]):
    x=22+i*395
    rect(x,108,365,193,white)
    label(x+182,155,a,33)
    rect(x+24,205,317,78,teal if i<2 else rust)
    label(x+182,242,b,35,white)
save("missed-rule")

start(537)
label(305,48,"変更前",36)
label(895,48,"変更後",36,teal)

overlay=im
start(460)
product(28,False)
product(618,False,True)
overlay.paste(im,(0,150))
im=overlay
save("restock")

start(222)
for i,t in enumerate(["通知を申し込む","商品が再入荷","メールが届く"]):
    x=21+402*i
    rect(x,56,350,110,teal if i!=1 else navy)
    label(x+175,108,t,37,white)
    if i<2:
        label(x+375,108,"→",39)
save("notify")
