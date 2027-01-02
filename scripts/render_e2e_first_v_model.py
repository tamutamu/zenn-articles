"""Run from the repository root with Python and Pillow."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

out = Path("images/e2e-first-v-model")
out.mkdir(parents=True, exist_ok=True)
ink, blue, pale, red, gray, white = "#142948", "#005DAB", "#E3EFFB", "#A83D17", "#52677D", "white"


def start(h):
    global im, d
    im = Image.new("RGB", (2800, h * 2), "#F8FAFD")
    d = ImageDraw.Draw(im)


def label(x, y, text, size=34, color=ink):
    f = ImageFont.truetype("C:/Windows/Fonts/NotoSansJP-VF.ttf", size*2)
    f.set_variation_by_axes([670])
    d.text((2*x, 2*y), text, font=f, fill=color, anchor="mm")


def block(x, y, w, text, bg=pale, fg=ink, size=34):
    d.rounded_rectangle((2*x-w, 2*y-80, 2*x+w, 2*y+80), 14, bg)
    label(x, y-2, text, size, fg)


def line(points, color=gray, width=4):
    d.line([(2*x, 2*y) for x, y in points], fill=color, width=width*2)


def save(name):
    im.resize((1400, im.height//2), Image.Resampling.LANCZOS).save(out / (name+".png"))


start(560)
d.polygon([(860, 56), (1420, 660), (300, 660)], fill=pale)
label(430, 221, "コンポーネント", 32)
label(430, 272, "自動テスト", 34)
d.polygon([(276, 686), (1444, 686), (1700, 962), (20, 962)], fill=blue)
label(430, 416, "全機能の E2E", 56, white)
label(1090, 188, "内部の条件を詰める", 39)
label(1090, 253, "境界値・例外・競合", 32, gray)
label(1145, 392, "利用者の目的を試す", 38, blue)
label(1145, 457, "入力から最終結果まで", 31, gray)
save("foundation")

start(660)
line([(170, 88), (700, 562), (1230, 88)], blue, 9)
for i, (a, b) in enumerate([("業務要件", "受入テスト"), ("システム設計", "システムテスト"), ("部品間の設計", "結合テスト"), ("詳細設計", "単体テスト")]):
    x, y = 170+i*122, 88+i*112
    line([(x,y), (1400-x,y)], "#B5C8DA", 3)
    block(x, y, 317, a)
    block(1400-x, y, 317, b, red if i==3 else pale, white if i==3 else ink)
block(700, 562, 305, "実装", blue, white)
save("v")

start(563)
for x, name in [(405,"要件を決める"), (780,"実装を繰り返す"), (1160,"リリース判断")]:
    label(x, 60, name)
for x in [588, 972]:
    line([(x,109),(x,522)], "#CCD8E5", 2)
for i, name in enumerate(["人", "部品", "E2E"]):
    label(108, 173+i*139, name, 38)
for i, row in enumerate([["期待結果を合意","差分をレビュー","受入・残るリスク"], ["", "実装と同時に検証", "回帰テスト"], ["シナリオを書く","対象機能を実行","全機能を実行"]]):
    for j, t in enumerate(row):
        if t:
            block([405,780,1160][j], 173+i*139, 348, t, blue if i==2 else pale, white if i==2 else ink, 32)
save("process")

start(425)
for i, (x, t) in enumerate([(162,"カート"), (690,"支払い確認"), (1232,"注文履歴")]):
    if i:
        label(x-267, 189, "→", 62, gray)
    label(x, 65, t)
    block(x, 192, 312, ["商品 5,000円","送料 0円","合計 5,600円"][i], red if i==2 else blue, white, 37)
line([(160,260),(160,290),(1230,290),(1230,260)],red)
label(700,355,"注文確定時に送料を再計算。確認画面と600円ずれた",39,red)
save("order")

start(440)
for x,t in [(140,"商品合計"),(540,"4,999円"),(870,"5,000円"),(1200,"5,001円")]:
    label(x,65,t)
for i, row in enumerate([["送料","600円","0円","0円"],["注文総額","5,599円","5,000円","5,001円"]]):
    for j,t in enumerate(row):
        block([140,540,870,1200][j], 187+i*112, 249 if not j else 306,t,blue if j==2 else pale,white if j==2 else ink,38)
label(700,393,"送料の境界は部品で検証。中央の注文は履歴まで通す",32,gray)
save("boundary")

start(550)
for i,row in enumerate([["対象","入口","最後に確かめるもの"],["Webアプリ","注文を確定","履歴に残った請求額"],["公開API","注文を送信","再取得した注文の内容"],["夜間バッチ","入力ファイルを配置","翌朝の出力ファイル"],["ライブラリ","公開関数を呼ぶ","呼び出し元が受け取る値"]]):
    for j,t in enumerate(row):
        block([190,620,1130][j], 68+i*103, [325,510,476][j], t, blue if not i else pale,white if not i else ink,34)
save("boundary-map")


start(582)
line([(190,75),(700,455),(1210,75)],blue,9)
for i,(a,b) in enumerate([("業務要件","受入判断"),("設計","システム検証")]):
    x,y = 190+i*185,75+i*142
    line([(x,y),(1400-x,y)],"#B5C8DA",3)
    block(x,y,315,a)
    block(1400-x,y,315,b)
block(700,365,680,"実装 ＋ 部品の自動テスト ＋ 結合確認",red,white,32)
block(700,498,1290,"E2E　　 受入例を決める　 →　 変更のたびに試す　 →　 全機能で確認",blue,white,32)
save("new-v")

start(462)
for i, row in enumerate([
    ["実験", "DBの保存額", "期待した額", "単体", "受入"],
    ["A", "5,600円", "5,600円", "合格", "合格"],
    ["B", "5,600円", "5,000円", "合格", "失敗"],
    ["C", "5,000円", "5,000円", "合格", "合格"],
]):
    for j, t in enumerate(row):
        bg = blue if not i else red if (i,j) in [(1,2),(2,4)] else pale
        block([115,412,780,1070,1275][j], 70+i*106, [150,340,340,182,182][j],
              t, bg, ink if bg==pale else white, 38)
save("verdict")

start(470)
for i,(who,action,goal) in enumerate([
    ("業務担当者", "受入基準を決める", "保存額は5,000円"),
    ("AI とレビュアー", "テストを作り、承認", "入力・観測先・期待値を固定"),
    ("実装エージェント", "実装と単体テストを修正", "失敗したら、再び修正"),
    ("CI とレビュアー", "承認済みの版で再実行", "設計と結果を見て合否判定"),
]):
    y = 70+i*108
    block(195,y,354,who,blue,white,32)
    label(636,y,action,34)
    label(895,y,"→",38)
    label(1150,y,goal,30,blue)
save("review")

start(375)
for i,t in enumerate(["受入テスト","注文API","SQLite"]):
    block(206+468*i,88,360,t,blue,white,41)
    if i<2:
        label(440+468*i,88,"→",45)
label(440,164,"HTTP",29)
label(909,164,"書き込み",29)
line([(1142,142),(1142,232),(206,232),(206,142)],blue,5)
label(206,157,"↑",50,blue)
label(700,307,"APIを停止し、別の接続で保存額を読む",39,blue)
save("scope-api")
