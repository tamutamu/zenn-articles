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
本文の数値はすべて実測です。評価データは合成したもので、画面は検証用のチームのものです。図の中の件数やタスク名は例です。
:::

## AI業務マネージャーの機能

AI業務マネージャーは、次の 5 つのタイミングで動きます。

![1 毎朝 9 時に今日やることを届ける、2 投稿と会議のたびに SharePoint に反映する、3 1 時間ごとにホームを更新する、4 1 日 1 回サイトを見直す、5 毎週金曜に振り返りを届ける](/images/teams-ai-task-manager-sakura/fig-day.png)

### 1. 毎朝 9:00: 今日やることを Teams に届ける

期限切れ・今日が期限・今週が期限のタスクの件数と、優先して進めるタスクを送ります。

![朝のブリーフィングのカード。件数と優先して進めるタスクが並ぶ](/images/teams-ai-task-manager-sakura/fig-step1.png)

### 2. 投稿・会議のたび: タスク・ページ・勤怠を SharePoint に反映する

投稿の内容に応じて、反映先を AI が決めます。担当者や期限が読み取れない依頼は、登録する前にカードで確認します。

![依頼はタスクに、共有はページに、休みの連絡は勤怠に反映される](/images/teams-ai-task-manager-sakura/fig-step2.png)

実際の画面では、投稿のあとに次のカードが届きます。

![チャネルに依頼を投稿すると「タスクを登録しました」のカードが届く](/images/teams-ai-task-manager-sakura/registered-card.png)

同じ話題の投稿が続いた場合は、ページを増やさずに、同じページを最新の内容に更新します。

![契約の投稿でページができ、窓口の変更の投稿で同じページが更新される](/images/teams-ai-task-manager-sakura/fig-page-update.png)

### 3. 1 時間ごと: SharePoint のホームを更新する

新着のページ、目的別のグループ、これからの予定を並べ直します。グループの分け方と見出しは AI が決めます。

![ホームの構成。上からクイック リンク、新着と目的別、これからの予定、チームのタスク](/images/teams-ai-task-manager-sakura/fig-home.png)

### 4. 1 日 1 回: サイト全体を見直す

増えたページを次の 4 つの方法で整理します。実行した内容はカードで知らせ、72 時間以内なら取り消せます。ページは削除しません。

![サイトの見直しでできる 4 つの操作: タイトルを直す、1 ページにまとめる、アーカイブする、元に戻す](/images/teams-ai-task-manager-sakura/fig-review.png)

### 5. 毎週 金曜: 1 週間の振り返りを Teams に届ける

完了・新規・期限切れ・来週が期限のタスクの件数と、今週完了したタスクを送ります。

![週次の振り返りのカード。件数と今週完了したタスクが並ぶ](/images/teams-ai-task-manager-sakura/fig-step5.png)

---

ここからは技術的な内容です。

## システム構成

![Teams の投稿が VPS 上のサーバーとワーカーに届き、ワーカーがさくらのAI Engine と SharePoint を呼ぶ](/images/teams-ai-task-manager-sakura/fig-arch.png)

- Node.js 24、TypeScript、Teams SDK、SQLite で作っています。
- タスクと勤怠のデータは SharePoint のリストに保存します。
- さくらのVPS はメモリ 1GB のプランで、使用量は約 430MB です。

## エージェントとツール

AI には、SharePoint を操作するツールを持たせています。AI は投稿を読んで、使うツールを選びます。

![AI がツールを呼び出し、ツールが内容を確認して SharePoint に反映する。反映できないときは理由を AI に返す](/images/teams-ai-task-manager-sakura/fig-guard.png)

ツールは内容を確認してから反映します。たとえば、根拠になる投稿がない更新や、議事録の書き換えは反映しません。その場合は理由を AI に返すので、AI は呼び出しを直せます。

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

### 呼び出し回数

SharePoint への反映で AI を呼ぶ回数は、投稿 1 件あたり 1〜3 回です。1 日の上限を 90 回にしていて、無償枠 (月 3,000 回) に収まります。

## 実装で注意する点

- 会議の文字起こしは RSC の権限 `OnlineMeetingTranscript.Read.Chat` だけで取得できます。ただしボットだけのアプリは会議に追加できないため、manifest に会議タブを追加します。
- SharePoint の日付列に UTC 0:00 で書き込むと、前日の日付として表示されます。UTC 12:00 で書き込みます。
- `Sites.Selected` の権限ではリストを作成できず、403 エラーになります。ビューや標準の Web パーツも Graph では操作できないため、証明書を使った SharePoint REST を併用します。
- `temperature: 0` を指定しても出力は毎回同じにはなりません。精度は 1 回の数値ではなく、複数回の範囲で評価します。

<!-- リポジトリを公開する場合は、ここに URL と再現手順へのリンクを追記する -->
