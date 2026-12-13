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

登録したタスクは SharePoint のリストに入ります。朝会ではボードを映して、カードを動かしながら進み具合を確認できます。

![SharePoint のタスクのボード。1 アプリが用意したビュー、2 投稿から登録したタスク](/images/teams-ai-task-manager-sakura/shot-board.png)

![担当者別のビュー。1 担当者ごとにまとめて表示、2 期限切れは赤で表示](/images/teams-ai-task-manager-sakura/shot-owner.png)

#### 共有 → ページ

![実際の画面。1 契約を共有する投稿、2 SharePoint にページを作った、3 ページに最新の状況を書いた、4 72 時間は取り消せる](/images/teams-ai-task-manager-sakura/shot-page.png)

カードの「開く」を押すと、AI が作ったページが開きます。

![AI が作った SharePoint のページ。1 ページの名前と目的、2 投稿から読み取った値、3 変更の経緯はバージョン履歴に残る](/images/teams-ai-task-manager-sakura/shot-sp-page.png)

同じ話題の投稿が続いた場合は、ページを増やさずに、同じページを最新の内容に更新します。

![1 件目の投稿から読み取った値と、2 件目の投稿で更新した窓口。今の値と 1 月からの値を並べている](/images/teams-ai-task-manager-sakura/shot-sp-update.png)

#### 休みの連絡 → 勤怠

![実際の画面。1 休みの連絡、2 休みの日ごとに返信が届く、3 勤怠リストに記録した](/images/teams-ai-task-manager-sakura/shot-attendance.png)

記録した休みは、SharePoint の勤怠リストで一覧できます。

![勤怠リストの「今後の休み・在宅」ビュー。1 用意したビュー、2 休みの連絡から 1 人 1 日 1 行で記録](/images/teams-ai-task-manager-sakura/shot-att-list.png)

### 3. 1 時間ごと: SharePoint のホームを更新する

新着のページ、目的別のグループ、これからの予定を並べ直します。グループの分け方と見出しは AI が決めます。

![実際のホーム。1 クイック リンク、2 新着のページ、3 目的別のグループ、4 これからの予定、5 タスクの件数](/images/teams-ai-task-manager-sakura/shot-home.png)

### 4. 1 日 1 回: サイト全体を見直す

ページが増えると、名前が中身と合わなくなったり、終わった話題が残ったりします。AI は 1 日 1 回サイト全体を読み、名前を直す・1 ページにまとめる・アーカイブする・元に戻す、の 4 つから必要な手入れだけをします。ページは削除しません。

実際に、次の 2 件を投稿したあとで見直しを動かしました。

![1 終わったイベント (12/10 のハッカソン) の共有、2 勉強会の延期の連絡](/images/teams-ai-task-manager-sakura/shot-review-posts.png)

見直しが終わると、何をなぜ変えたかがカードで届きます。

![1 勉強会のページの名前を直した (理由付き)、2 ハッカソンのページをアーカイブした、3 72 時間は取り消せる](/images/teams-ai-task-manager-sakura/shot-review-card.png)

ホームは次のように変わりました。

![見直し前と見直し後のホーム。1 勉強会のページの名前が「12月18日」から「2026年12月」に変わった、2 ハッカソンのページがアーカイブに移った](/images/teams-ai-task-manager-sakura/shot-review-home.png)

### 5. 毎週 金曜: 1 週間の振り返りを Teams に届ける

1 週間のまとめと、期限切れ・来週が期限のタスクが届きます。

![実際の週次の振り返り。1 1 週間のまとめ、2 件数、3 期限切れと来週が期限のタスク](/images/teams-ai-task-manager-sakura/shot-weekly.png)

## 会議の内容を SharePoint に反映する

チャネルの投稿だけでなく、Teams 会議で話した内容も SharePoint に反映します。会議のあとに議事録を書いて、タスクを登録し直す作業がなくなります。

### 1. 会議に AI業務マネージャーを追加する

予約した会議のチャットで「＋」を押し、AI業務マネージャーを選んで「保存」を押します。追加は会議ごとに 1 回だけです。

![会議に追加する画面。1 何をするアプリかの説明、2 「保存」で会議に追加する](/images/teams-ai-task-manager-sakura/shot-meet-add.png)

### 2. 文字起こしをオンにして会議をする

会議中は、いつもどおり話すだけです。AI業務マネージャーは会議の音声を聞いていません。読むのは Teams が作った文字起こしだけです。

![実際の会議。1 会議に追加した AI業務マネージャー、2 Teams の文字起こし](/images/teams-ai-task-manager-sakura/shot-meet-live.png)

### 3. 会議が終わると、数分で SharePoint に反映される

会議を終了すると、文字起こしを Microsoft Graph で取得し、AI が読みます。この会議では、終了から 3 分ほどで、ページが 1 つとタスクが 2 件できました。

![会議のあとに届いたカード。1 会議の内容から SharePoint のページを作った、2 会議で決まった作業をタスクとして登録した](/images/teams-ai-task-manager-sakura/shot-meet-cards.png)

担当が決まっていない「古いアクセスポイントの台数の確認」も、担当「未割当」のタスクとして登録されます。ページには、会議で話した日時や業者、期限がまとまります。

![会議から作られたページ。1 会議で話した内容、2 変更の経緯はバージョン履歴に残る](/images/teams-ai-task-manager-sakura/shot-meet-page.png)

:::message
ページ名の「車内」は、Teams の文字起こしが「社内」を聞き違えたものです。AI は文字起こしをそのまま読むので、聞き違いはページにも残ります。
:::

文字起こしを読む権限は、アプリを追加した会議にだけ付きます (RSC の `OnlineMeetingTranscript.Read.Chat`)。テナント全体の会議を読む強い権限は要りません。ただし、ボットだけのアプリは会議の「＋」の一覧に出てきません。そこで、上の画面の説明を表示するだけのタブを manifest に足して、会議に追加できるようにしています。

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

### 返信を待つかどうかの判断

投稿から 5 秒後に処理を始めます。返信を待つ必要があるかどうかは AI が判断します。

![用件が明確な投稿は 5 秒で処理を始める。返信が来そうな投稿は、AI が必要と判断したときだけ 90 秒待つ](/images/teams-ai-task-manager-sakura/fig-wait.png)

## 実装で注意する点

- SharePoint の日付列に UTC 0:00 で書き込むと、前日の日付として表示されます。UTC 12:00 で書き込みます。
- `Sites.Selected` の権限ではリストを作成できず、403 エラーになります。ビューや標準の Web パーツも Graph では操作できないため、証明書を使った SharePoint REST を併用します。

<!-- リポジトリを公開する場合は、ここに URL と再現手順へのリンクを追記する -->
