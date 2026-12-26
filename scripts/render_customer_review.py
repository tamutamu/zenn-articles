"""Illustrations for the customer review article. Run from repository root."""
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


start(510)
for pts, color in [([(600, 12), (331, 238), (869, 238)], mint),
                   ([(320, 248), (880, 248), (973, 326), (227, 326)], navy),
                   ([(216, 336), (984, 336), (1165, 488), (35, 488)], teal)]:
    d.polygon([(2*x, 2*y) for x,y in pts], color)
label(600, 142, "合意後", 31)
label(600, 193, "単体テストを書く", 33)
label(600, 283, "お客様が使って、仕様を決める", 35, white)
label(600, 387, "まず、受注から請求まで通す", 44, white)
label(600, 448, "業務シナリオの E2E テスト", 32, white)
save("priorities")

start(410)
for i, row in enumerate([["実装とE2E", "単体テスト", "お客様が確認", "3つを修正"],
                         ["実装とE2E", "お客様が確認", "2つを修正", "単体テスト"]]):
    y = 42 + i*195
    label(600,y,["実装・E2E・単体テストを修正","実装とE2Eを修正してから単体テストを書く"][i],34)
    for j,t in enumerate(row):
        bg = rust if "修正" in t else teal if "確認" in t else navy
        rect(26+296*j,y+48,258,87,bg)
        label(155+296*j,y+89,t,32,white)
        if j<3:
            label(303+296*j,y+89,"→",33)
save("sequence")

start(490)
for j,t in enumerate(["受注","出荷","売上","請求"]):
    label(328+j*198,54,t,35)
for i in range(4):
    y=104+i*94
    label(96,y+34,["受注を追加","出荷を追加","売上を追加","請求を追加"][i],29)
    rect(229,y,792,71,"#DFE6EB")
    rect(229,y,198*(i+1),71,teal)
    for j in range(i+1):
        label(328+j*198,y+33,["注文番号","出荷数","売上額","請求書"][j],31,white)
    label(1105,y+34,"完成" if i==3 else "途中",31,teal if i==3 else gray)
save("one-scenario")

start(476)
label(600,49,"得意先は同じ。納品先は本店と支店の2か所。",37)
for i,t in enumerate(["最初の仕様では1枚","お客様が必要なのは2枚"]):
    x=30+590*i
    rect(x,100,550,340,white)
    label(x+275,146,t,33,gray if not i else teal)
    rect(x+35,190,480,3,mint)
    if i==0:
        label(x+275,267,"本店・支店　合計",33)
        label(x+275,353,"30,000円",54)
    else:
        for j,s in enumerate(["本店　10,000円","支店　20,000円"]):
            rect(x+35,219+j*98,480,80,mint)
            label(x+275,257+j*98,s,36,teal)
save("invoices")

start(420)
for j,t in enumerate(["得意先","納品先","月","まとめ方"]):
    label([160,424,690,1000][j],53,t)
for i,row in enumerate([["同じ","同じ","同じ","1枚にまとめる"],["同じ","異なる","同じ","分ける"],["同じ","同じ","異なる","分ける"],["異なる","同じ","同じ","分ける"]]):
    y=92+i*78
    rect(25,y,1150,70,white)
    for j,t in enumerate(row):
        label([160,424,690,1000][j],y+32,t,32,teal if j==3 else rust if t=="異なる" else navy)
save("rules")


start(340)
for i,t in enumerate(["受注","出荷","売上","請求"]):
    x=154+296*i
    label(x,58,t,38)
    rect(x-125,120,250,95,teal if not i else navy)
    label(x,164,["納品先を入力","出荷を記録","金額を計上","請求書を発行"][i],32,white)
    if i<3:
        label(x+148,163,"→",33)
label(600,276,"請求書のもとになる売上を、受注までさかのぼる",35,teal)
save("source")

start(394)
for x,t in [(269,"今月の納品は3回"), (932,"請求書は2枚")]:
    label(x,52,t,38)
for i,t in enumerate(["本店　 6,000円","本店　 4,000円","支店　20,000円"]):
    rect(58,106+i*91,420,78,white)
    label(268,142+i*91,t,36)
for i,t in enumerate(["本店　10,000円","支店　20,000円"]):
    rect(720,106+i*182,420,169-i*91,mint)
    label(930,187+i*137,t,39,teal)
for y,z in [(145,190),(236,190),(327,327)]:
    d.line([(960,2*y),(1410,2*z)],teal,7)
save("grouping")
