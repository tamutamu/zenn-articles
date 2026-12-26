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

start(418)
rect(42, 30, 1116, 97, navy)
label(600,75,"利用者から見た振る舞いが増えるか？",42,white)
for x, answer, action, example, color in [
    (310,"はい","E2Eを追加","代理人の名前が履歴に残る",teal),
    (890,"いいえ","部品のテストを追加","同じボタンの表示条件が増える",navy)
]:
    label(x,172,answer,33,color)
    rect(x-267,224,534,147,mint if color==teal else "#E6E9ED")
    label(x,265,action,40,color)
    label(x,329,example,31,gray)
save("coverage-choice")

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

start(470)
for i, title in enumerate(["承認ボタンを表示", "承認ボタンを非表示"]):
    x = 30+580*i
    label(x+280, 45, title, 37, teal if not i else navy)
    rect(x,96,560,340,white)
    rect(x,96,560,71,navy)
    label(x+280,129,"申請詳細　#1042",32,white)
    label(x+280,216,"申請者　　　田中",32)
    label(x+280,278,"申請額　10,000円",32)
    rect(x+35,339,210,70,paper)
    label(x+140,372,"戻る",31)
    if not i:
        rect(x+315,339,210,70,teal)
        label(x+420,372,"承認",31,white)
save("approval-button")

start(395)
label(600,46,"表示条件の組み合わせ　32通り",40)
for i,t in enumerate(["権限","本人か","申請状態","金額","部署"]):
    x=128+236*i
    rect(x-100,100,200,70,mint)
    label(x,133,t,32,teal)
    if i<4:
        label(x+118,132,"×",31)
for i in range(32):
    rect(41+i*35,219,29,52,teal if i==0 else "#BBC9D6")
label(150,329,"表示　1通り",36,teal)
label(862,329,"非表示　31通り",36)
save("approval-cases")


def panel(x, y, width, text, bg=mint, fg=teal, size=33):
    rect(x, y, width, 78, bg)
    label(x + width//2, y+37, text, size, fg)


start(332)
for i, (a,b,c) in enumerate([
    ("鈴木が開く", "承認を押す", "田中に結果が届く"),
    ("田中本人が開く", "承認ボタンなし", "審査中のまま"),
]):
    y = 108 + i*105
    panel(28,y,318,a,navy,white)
    label(380,y+37,"→",42)
    panel(415,y,331,b,teal if not i else white,white if not i else navy)
    label(781,y+37,"→",42)
    panel(816,y,356,c)
label(600,46,"田中の申請を、誰が開くか",40)
save("two-paths")

start(427)
for x,t in [(212,"申請を開く人"),(601,"正しい実装"),(984,"部署チェックなし")]:
    label(x,53,t,35)
for i,(person,visible) in enumerate([("鈴木　同じ部署",True),("田中　申請者本人",False),("山田　別の部署",False)]):
    y=108+100*i
    panel(28,y,368,person,navy,white)
    for x,show in [(442,visible),(822,i!=1)]:
        wrong = show != visible
        panel(x,y,322,"承認" if show else "ボタンなし",rust if wrong else teal if show else white,white if show else gray)
    label(788,y+35,"≠" if i==2 else "＝",36,rust if i==2 else gray)
save("missing-check")

start(441)
label(600,47,"鈴木が休みの日は、佐藤が代理で承認",38)
for i,(who,role) in enumerate([("鈴木","通常の承認者"),("佐藤","代理人")]):
    x=35+582*i
    rect(x,104,548,305,white)
    panel(x,104,548,who+" の画面　｜　"+role,navy,white,31)
    label(x+274,229,"申請 #1042　田中",33)
    panel(x+142,291,264,"承認",teal,white,37)
save("delegate-button")

start(453)
for i,t in enumerate(["通常の承認履歴","代理の承認履歴"]):
    x=32+i*582
    rect(x,29,554,398,white)
    panel(x,29,554,t,navy,white,36)
    label(x+277,162,"申請 #1042　田中",32)
    rect(x+62,223,5,126,teal)
    for j,s in enumerate(["田中が申請",["鈴木が承認","佐藤が代理承認"][i]]):
        y=229+110*j
        d.ellipse(((x+51)*2,(y-13)*2,(x+77)*2,(y+13)*2),fill=teal)
        if i and j:
            rect(x+112,y-39,400,84,mint)
        label(x+310,y,s,38,teal if i and j else navy)
save("delegate-history")
