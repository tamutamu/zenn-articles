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


def product(x, available, notify=False, status=None):
    rect(x,24,554,420 if notify else 319,white)
    # A small two-tone mug
    d.ellipse(((x+122)*2,144,(x+193)*2,280),outline=navy,width=16)
    d.rounded_rectangle(((x+48)*2,110,(x+151)*2,318),28,teal)
    rect(x+48,55,103,35,teal)
    rect(x+48,87,103,12,mint)
    label(x+367,81,"マグカップ",40)
    label(x+367,142,"1,200円",34,gray)
    label(x+277,208,status or ("在庫あり" if available else "在庫切れ"),32,teal if available else rust)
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


start(526)
for i, (title, caption) in enumerate([
    ("従来のピラミッド", "各層に何本ずつ書くか"),
    ("今回の提案", "何から確かめるか"),
]):
    x=300+600*i
    label(x,44,title,36)
    label(x,99,caption,30,gray)
    def band(top,bottom,color):
        pts=[(x + sign*depth*.77,145+depth) for depth,sign in
             [(top,-1),(top,1),(bottom,1),(bottom,-1)]]
        d.polygon([(int(a*2),2*b) for a,b in pts],color)
    if i==0:
        band(0,144,mint)
        band(150,241,"#C5D9DE")
        band(247,350,navy)
        label(x,244,"E2E",32)
        label(x,339,"結合テスト",32)
        label(x,440,"単体テスト",38,white)
    else:
        band(0,210,mint)
        band(216,350,teal)
        label(x,274,"② 単体",32)
        label(x,320,"条件を網羅",31)
        label(x,395,"① E2E",38,white)
        label(x,453,"業務の振る舞いを確認",34,white)
save("compare-order")

start(483)
for j,t in enumerate(["商品を選ぶ","カートに追加","注文を確定","履歴を開く"]):
    label(315+j*247,51,t,32)
for i in range(4):
    y=105+94*i
    label(100,y+32,["商品ページ","カート","注文処理","注文履歴"][i],30,navy)
    for j,t in enumerate(["商品名","数量","注文番号","購入した商品"]):
        x=195+j*247
        rect(x,y,239,73,teal if i==j else mint if i>j else "#E5EAEE")
        if j<=i:
            label(x+119,y+34,t,31,white if j==i else navy)
save("grow-checkout")

start(354)
label(600,46,"「お一人様1個まで」。もう一度注文できる？",38)
for i, (rule, result) in enumerate([("1回の注文につき1個","もう1個買える"),("期間中、1人につき1個","もう買えない")]):
    y=109+i*120
    rect(30,y,458,90,navy)
    label(259,y+43,rule,33,white)
    label(640,y+43,"1個購入後 →",32,gray)
    rect(796,y,374,90,mint)
    label(983,y+43,result,37,teal)
save("second-order")

start(381)
for i,(t,c) in enumerate([("条件の数",gray),("組み合わせ",navy),("ボタンの状態",teal)]):
    label(164,76+i*111,t,35,c)
for j,n in enumerate([3,5,8,10]):
    x=325+j*217
    for i,t in enumerate([str(n),f"{2**n:,}通り","2通り"]):
        rect(x,32+i*111,201,90,[white,navy,mint][i])
        label(x+100,74+i*111,t,35,[navy,white,teal][i])
save("growing-inputs")

start(370)
product(28,True,status="初回　・　在庫あり")
product(618,False,status="購入済み　・　在庫あり")
save("after-purchase")

start(236)
for i, step in enumerate(["メモを書く", "保存する", "開き直して読む"]):
    x = 24 + 401*i
    rect(x, 66, 350, 100, teal if i == 2 else navy)
    label(x + 175, 113, step, 38, white)
    if i < 2:
        label(x + 375, 113, "→", 38)
save("note-flow")

start(320)
label(600, 50, "本文を保存できるのは 1〜100 文字", 40)
for i, (length, allowed) in enumerate([(0, False), (1, True), (100, True), (101, False)]):
    x = 24 + 294*i
    rect(x, 107, 270, 166, mint if allowed else white)
    label(x + 135, 153, f"{length}文字", 37)
    label(x + 135, 227, "保存できる" if allowed else "保存できない", 33, teal if allowed else rust)
save("note-limits")


start(272)
for i,(who,step) in enumerate([
    ("利用者", "15時を予約"),
    ("店", "予約表に載る"),
    ("次の利用者", "15時を選べない"),
]):
    x=24+i*401
    label(x+175,57,who,33)
    rect(x,105,350,110,teal if i==2 else navy)
    label(x+175,157,step,36,white)
    if i<2:
        label(x+375,157,"→",38)
save("booking-e2e")

start(417)
for j,text in enumerate(["枠を選ぶ","予約を確定","店と利用者に反映"]):
    label(400+j*296,51,text,32)
for i,step in enumerate(["空き枠の画面","予約処理","店の予約表"]):
    y=95+i*100
    label(116,y+38,step,29)
    for j,action in enumerate(["15時を選ぶ","同じ枠を確定","予約表と空き枠を見る"]):
        rect(261+j*296,y,277,80,teal if i==j else mint if i>j else "#E5EAEE")
        if j<=i:
            label(400+j*296,y+38,action,26 if j==2 else 31,white if i==j else navy)
save("booking-progress")

start(493)
for x,t in [(222,"空きがある"),(600,"締切前"),(978,"予約できる")]:
    label(x,55,t,38)
for i,row in enumerate([("はい","はい","はい"),("はい","いいえ","いいえ"),("いいえ","はい","いいえ"),("いいえ","いいえ","いいえ")]):
    y=100+i*89
    rect(30,y,1140,73,mint if i==0 else white)
    for x,t in zip([222,600,978],row):
        label(x,y+34,t,34,teal if i==0 and x==978 else navy)
save("booking-conditions")

def card(x, y, heading):
    rect(x, y, 360, 371, white)
    rect(x, y, 360, 66, navy)
    label(x+180,y+32,heading,32,white)


start(512)
for i,heading in enumerate(["① 予約する人","② お店の予約表","③ 次に予約する人"]):
    x=20+400*i
    card(x,54,heading)
    label(x+180,156,"土曜日の予約",32)
    for j,time in enumerate(["14:30","15:00","15:30"]):
        y=190+j*62
        rect(x+22,y,316,51,mint if j==1 else paper)
        label(x+88,y+24,time,29)
        values=[["空き","予約する","空き"],["空き","予約あり","空き"],["空き","予約済み","空き"]][i]
        if j == 1 and i != 1:
            bg = teal if i == 0 else "#E4E9EE"
            d.rounded_rectangle((2*(x+147), 2*(y+3), 2*(x+321), 2*(y+47)), 14, bg)
        color = white if i==0 and j==1 else gray if i==2 and j==1 else teal
        label(x+233,y+24,values[j],29,color)
    label(x+180,390,["15時を選ぶ","15時の予約を確認","15時は選べない"][i],28)
    if i<2:
        label(x+380,249,"→",35)
save("booking-screens")

start(307)
for i, (title, steps) in enumerate([
    ("仕様確認が後になる", ["実装", "条件を網羅", "店で確認", "実装とテストを修正"]),
    ("重要な要件から確かめる", ["予約を通す", "店で確認", "実装とE2Eを調整", "条件を網羅"]),
]):
    y=23+i*140
    label(600,y+22,title,31)
    for j, step in enumerate(steps):
        x=23+294*j
        rect(x,y+56,270,64,teal if step=="店で確認" else navy)
        label(x+135,y+86,step,25,white)
        if j<3:
            label(x+282,y+85,"→",24)
save("booking-feedback")

start(330)
for i,(scenario, test, detail) in enumerate([
    ("当日の受付締切を早める","単体テスト","締切の前後で予約可否を判定"),
    ("取り消した枠を開放する","E2Eテスト","取り消し → 別の人が15時を予約"),
]):
    y=25+i*153
    rect(24,y,556,121,white)
    rect(620,y,556,121,mint)
    label(302,y+58,scenario,34)
    label(600,y+58,"→",33)
    label(898,y+33,test,34,teal)
    label(898,y+85,detail,28)
save("booking-changes")

start(360)
for i,(rule, after, slot) in enumerate([
    ("申込みで確定する仕様", "予約確定", "15時は予約済み"),
    ("店の承認で確定する仕様", "承認待ち", "承認時に枠を確保"),
]):
    y=28+i*153
    for j,(width,step,color) in enumerate([
        (420,rule,navy),(270,after,mint),(366,slot,paper)
    ]):
        x=[24,466,758][j]
        rect(x,y+42,width,79,color)
        label(x+width//2,y+79,step,30,white if j==0 else navy)
    label(600,y+15,"客が15時の予約を申し込んだ直後",27,gray)
save("booking-expectations")
