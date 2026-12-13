---
title: "Teams の会話から、AI がチームの SharePoint を運営する「AI業務マネージャー」をさくらのAI Engine で作った"
emoji: "🗂️"
type: "tech"
topics: ["sakuracloud", "ai", "microsoftteams", "sharepoint", "typescript"]
published: false
---

## これまでのマネージャーの作業

チームのマネージャーは Teams の投稿を確認して、タスク・勤怠・共有された情報を手動で SharePoint に反映しています。手作業なので反映漏れが起きますし、マネージャーが休みの日は投稿が整理されないまま残ります。

![Before: メンバーの 4 つの投稿をマネージャーが確認して手動で SharePoint に反映する。2 件は反映漏れと見落としになる。マネージャーが休みの日は投稿が整理されない](/images/teams-ai-task-manager-sakura/fig-before.png)

## AI業務マネージャーを入れたあと

マネージャーが手作業でしていた確認と反映を、AI が自動で行うようにしました。これが今回作った「AI業務マネージャー」です。メンバーはこれまでどおり Teams に投稿するだけで済みます。

![After: 同じ 4 つの投稿を AI業務マネージャーが確認し、4 件とも SharePoint に反映する。担当が決まっていないものはカードで確認する](/images/teams-ai-task-manager-sakura/fig-after.png)

AI にはさくらのAI Engine を使い、サーバーはさくらのVPS (メモリ 1GB) で 24 時間動かしています。

:::message
本文の数値はすべて実測です。評価データは合成したもので、画面は検証用のチームのものです。人の名前とアイコンは伏せています。図の中の件数やタスク名は例です。
:::

## AI業務マネージャーの機能

AI業務マネージャーは、次の 5 つのタイミングで動きます。

![1 毎朝 9 時に今日やることを届ける、2 投稿と会議のたびに SharePoint に反映する、3 1 時間ごとにホームを更新する、4 1 日 1 回サイトを見直す、5 毎週金曜に振り返りを届ける](/images/teams-ai-task-manager-sakura/fig-day.png)

### 1. 毎朝 9:00: 今日やることを Teams に届ける

チャネルに、今日の状況と優先して進めるタスクが届きます。

![実際の朝のブリーフィング。1 今日の状況の要約、2 優先して進めるタスク、3 件数、4 直近 24 時間に変わったタスク、5 SharePoint のボードとカレンダーを開くボタン](/images/teams-ai-task-manager-sakura/shot-briefing.png)

### 2. 投稿・会議のたび: タスク・ページ・勤怠を SharePoint に反映する

投稿の内容に応じて、反映先を AI が決めます。担当者や期限が読み取れない依頼は、登録する前にカードで確認します。

![依頼はタスクに、共有はページに、休みの連絡は勤怠に反映される](/images/teams-ai-task-manager-sakura/fig-step2.png)

#### 依頼 → タスク

![実際の画面。1 メンバーの投稿、2 AI が登録したタスク。担当と期限も投稿から読み取る](/images/teams-ai-task-manager-sakura/shot-task.png)

#### 共有 → ページ

![実際の画面。1 契約を共有する投稿、2 SharePoint にページを作った、3 ページに最新の状況を書いた、4 72 時間は取り消せる](/images/teams-ai-task-manager-sakura/shot-page.png)

カードの「開く」を押すと、AI が作ったページが開きます。

![AI が作った SharePoint のページ。1 ページの名前と目的、2 投稿から読み取った値、3 変更の経緯はバージョン履歴に残る](/images/teams-ai-task-manager-sakura/shot-sp-page.png)

同じ話題の投稿が続いた場合は、ページを増やさずに、同じページを最新の内容に更新します。

![1 件目の投稿から読み取った値と、2 件目の投稿で更新した窓口。今の値と 1 月からの値を並べている](/images/teams-ai-task-manager-sakura/shot-sp-update.png)

#### 休みの連絡 → 勤怠

![実際の画面。1 休みの連絡、2 休みの日ごとに返信が届く、3 勤怠リストに記録した](/images/teams-ai-task-manager-sakura/shot-attendance.png)

### 3. 1 時間ごと: SharePoint のホームを更新する

新着のページ、目的別のグループ、これからの予定を並べ直します。グループの分け方と見出しは AI が決めます。

![実際のホーム。1 クイック リンク、2 新着のページ、3 目的別のグループ、4 これからの予定、5 タスクの件数](/images/teams-ai-task-manager-sakura/shot-home.png)

### 4. 1 日 1 回: サイト全体を見直す

増えたページを次の 4 つの方法で整理します。実行した内容はカードで知らせ、72 時間以内なら取り消せます。ページは削除しません。

![サイトの見直しでできる 4 つの操作: タイトルを直す、1 ページにまとめる、アーカイブする、元に戻す](/images/teams-ai-task-manager-sakura/fig-review.png)

### 5. 毎週 金曜: 1 週間の振り返りを Teams に届ける

1 週間のまとめと、期限切れ・来週が期限のタスクが届きます。

![実際の週次の振り返り。1 1 週間のまとめ、2 件数、3 期限切れと来週が期限のタスク](/images/teams-ai-task-manager-sakura/shot-weekly.png)

---

ここからは技術的な内容です。

## システム構成

![Teams の投稿は Azure Bot Service から HTTPS で VPS の Caddy に届き、Teams SDK がジョブを SQLite に積む。ワーカーがジョブを実行して、さくらのAI Engine と Microsoft Graph を呼び、カードを Bot Service 経由で Teams に送る](/images/teams-ai-task-manager-sakura/fig-arch.png)

| 部品 | 役割 |
| --- | --- |
| Azure Bot Service | Teams とボットの間でメッセージを中継します。投稿の受信も、カードの送信もここを通ります。 |
| Caddy | Bot Service からの HTTPS を受けて、アプリに渡します。 |
| Teams SDK | 投稿とカードの操作を受け取り、ジョブとして SQLite に積みます。 |
| SQLite | ジョブ、カードを送る先、取り消し用の記録、監査ログを保存します。 |
| ワーカー | 5 秒ごとにジョブを取り出して、AI とツールを呼びます。 |
| Microsoft Graph | SharePoint のリストとページの読み書き、会議の文字起こしの取得に使います。 |

アプリは Node.js 24 と TypeScript で書いた 1 つのプロセスで、systemd で動かしています。さくらのVPS はメモリ 1GB のプランで、使用量は約 430MB です。タスクと勤怠のデータは SharePoint のリストに保存します。

### Caddy を使う理由

Bot Service がメッセージを送る先の URL は、正式な証明書の HTTPS でなければなりません。Caddy は Let's Encrypt の証明書を自動で取得・更新するので、設定はドメイン名と転送先を書くだけで済みます。外に出すパスも `/api/messages` などに限れるので、それ以外のアクセスには 404 を返しています。

### SQLite を使う理由

データベースのサーバーを別に立てずに済み、メモリ 1GB の VPS に収まります。ジョブを SQLite に積んでおくと、プロセスを再起動しても処理が途中で消えません。

## エージェントとツール

AI には、SharePoint を操作するツールを持たせています。AI は投稿を読んで、使うツールを選びます。

![AI がツールを呼び出し、ツールが内容を確認して SharePoint に反映する。反映できないときは理由を AI に返す](/images/teams-ai-task-manager-sakura/fig-guard.png)

ツールは内容を確認してから反映します。たとえば、根拠になる投稿がない更新や、議事録の書き換えは反映しません。その場合は理由を AI に返すので、AI は呼び出しを直せます。

実際の投稿で、AI が呼んだツールは次のとおりでした。

| 投稿 | AI が呼んだツール | ページの結果 |
| --- | --- | --- |
| 来月から複合機のリース契約を始めます。月額2万円、期間は3年、窓口は総務部です。 | ページを作る、ページを更新する | 「複合機リース契約（2027年1月開始）」ができる |
| 窓口は来年から経理部に変わります。 | ページを更新する | 同じページの窓口が「総務部 (2027年1月から 経理部)」になる |

## さくらのAI Engine の使い方

| モデル | 用途 |
| --- | --- |
| `gpt-oss-120b` | タスクの抽出、日付の解釈、ページの更新、ホームの分類、サイトの見直し、要約 |
| `multilingual-e5-large` | 言い換えられたタスクの重複検出 |
| `whisper-large-v3-turbo` | 会議の録音の文字起こし |

### 返信を待つかどうかの判断

投稿から 5 秒後に処理を始めます。返信を待つ必要があるかどうかは AI が判断します。

![用件が明確な投稿は 5 秒で処理を始める。返信が来そうな投稿は、AI が必要と判断したときだけ 90 秒待つ](/images/teams-ai-task-manager-sakura/fig-wait.png)

### タスク抽出の精度

会議に付随する作業や「あとで共有します」のような軽い発言をタスクとして扱わないことをプロンプトに明記して、精度を改善しました。

![Precision はプロンプト v1 の 79.4% から、v3 の 94.6%、v4 の 96.4% に上がった](/images/teams-ai-task-manager-sakura/fig-precision.png)

## 実装で注意する点

- 会議の文字起こしは RSC の権限 `OnlineMeetingTranscript.Read.Chat` だけで取得できます。ただしボットだけのアプリは会議に追加できないため、manifest に会議タブを追加します。
- SharePoint の日付列に UTC 0:00 で書き込むと、前日の日付として表示されます。UTC 12:00 で書き込みます。
- `Sites.Selected` の権限ではリストを作成できず、403 エラーになります。ビューや標準の Web パーツも Graph では操作できないため、証明書を使った SharePoint REST を併用します。
- `temperature: 0` を指定しても出力は毎回同じにはなりません。精度は 1 回の数値ではなく、複数回の範囲で評価します。

<!-- リポジトリを公開する場合は、ここに URL と再現手順へのリンクを追記する -->
