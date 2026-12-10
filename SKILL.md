---
name: docs-driven-dev
description: docs/に置く文書（設計書、ADR、提案、調査メモ、監査報告、測定記録、教訓、手引き、およびROADMAP）の作成、改訂、完了、凍結、文書の分類、docs/体系の導入、設計書に沿った段階的な実装、ならびにブランチとworktreeの作成に使う。
---

# docs/を中心にした開発の進め方

このスキルは、開発の判断と経過を`docs/`配下の種別ごとの文書に分けて残し、文書の種別に応じて作業の順序を決める開発の進め方を定める。
正式な情報の置き場（正）は3つに分け、進捗の正は`docs/ROADMAP.md`の状態表、仕様の正はコードとそのドキュメントコメント（docコメント）、設計判断の正は`docs/adr/`のADR（設計判断の記録）に置く。
設計書は1つの作業を進めるための一時的な計画書であり、完了時に有効な内容をdocコメント、ADR、および手引きへ移してから凍結する。

各種別の汎用書式と運用規則は本スキルの`references/`にある基底規約に定めており、作業時は対象となる種別の基底規約を必ず読む。
対象リポジトリに下の表の「併読するリポジトリ側文書」（`docs/`配下の各`README.md`や`CONTRIBUTING.md`）が存在する場合は、そこに記された索引、用語、およびリポジトリ固有の規則を併読する。
基底規約とリポジトリの規約が食い違う箇所はリポジトリの規約に従い、規約の変更が望ましいと考えるときは利用者への提案にとどめる。

作業を進める主エージェントと組む4つの補助役割（設計や調査を検討する「議論の相手」、文書の分かりやすさを確かめる「初見の読者」、コードを書く「実装役」、文章を整える「推敲役」）の割り当てと手順は、実行環境に`agent-delegation`スキルまたはリポジトリ固有の委任規約があればそれに従う。
これらがない場合は、書き手の文脈を引き継がない独立したサブエージェントにそれぞれの役割を分担させる。

## 作業別の入口

1回の作業では、対象となる種別の基底規約と、対象リポジトリの該当文書（存在する場合）だけを読む。

| 種別 | 置き場 | 読む基底規約（本スキル） | 併読するリポジトリ側文書 |
|---|---|---|---|
| 文書の分類と書き方 | `docs/README.md`（`docs/`直下） | [references/overview.md](references/overview.md) | `docs/README.md` |
| 状態表と現在地 | `docs/ROADMAP.md` | [references/roadmap.md](references/roadmap.md) | `docs/ROADMAP.md` |
| 設計書 | `docs/plans/` | [references/plans.md](references/plans.md) | `docs/plans/README.md` |
| ADR | `docs/adr/` | [references/adr.md](references/adr.md) | `docs/adr/README.md` |
| 提案 | `docs/proposals/` | [references/proposals.md](references/proposals.md) | `docs/proposals/README.md` |
| 調査メモ | `docs/research/` | [references/research.md](references/research.md) | `docs/research/README.md` |
| 監査報告 | `docs/audits/` | [references/audits.md](references/audits.md) | `docs/audits/README.md` |
| 測定記録 | `docs/measurements/<設計書名>/` | [references/measurements.md](references/measurements.md) | `docs/measurements/README.md` |
| 教訓 | `docs/lessons/` | [references/lessons.md](references/lessons.md) | `docs/lessons/README.md` |
| 手引き | `docs/guides/` | [references/guides.md](references/guides.md) | `docs/guides/README.md` |
| ブランチ、worktree、コミット | リポジトリ全体 | [references/git-workflow.md](references/git-workflow.md) | `CONTRIBUTING.md` |

置き場に迷ったら、`references/overview.md`（およびリポジトリ固有の分類があれば`docs/README.md`）の判定順を上から当て、最初に当てはまった種別にする。
`docs/`の体系がまだないリポジトリで個別の文書作成を頼まれたときは、先に体系全体を導入すべきか確認して作業を止めず、依頼された文書を該当種別の基底規約に従って書く。

## マイルストーン作業の流れ

1つの機能開発や改善（マイルストーン）を進める作業は、利用者が求めた段階に応じて次の順に進む。
単発の文書作成や一部の段階だけを頼まれたときは、該当する段階だけを実行する。

1. 調査：外部の実装や論文で確かめた一次資料の事実を`docs/research/`に、対象リポジトリのコードやデータを調べた結果を`docs/audits/`に書く。新しい設計書の準備として調べるときは、議論の相手と互いの案を検討し、相手の主張を一次資料と照らし合わせて確かめる。
2. 提案：試す候補を利用者が選ぶ段階では、`references/proposals.md`に従って候補、根拠、費用と効果の見込み、および勧める順序を提案文書にまとめる。
3. 起案：利用者が候補を選んで起案を指示したら、`docs/lessons/README.md`の起案に関連する節と`references/plans.md`（および`docs/plans/README.md`）を読んで設計書を起案する。同じコミットで`docs/ROADMAP.md`の状態表に「起案」の行を足して「現在地」節を上書きし、元になった提案文書がある場合は、その中の「候補の扱い」節の表にある該当行を「設計書へ」に書き換える。
4. レビュー：起案または大きく改訂した設計書は、着手の前に`references/plans.md`の「レビュー」（およびリポジトリ固有の追加観点があれば`docs/plans/README.md`）に従って初見の読者、議論の相手、および推敲役のレビューを通す。
5. 着手：利用者が着手を指示したら、`references/git-workflow.md`と`CONTRIBUTING.md`に従って主ブランチ（`main`や`master`など）から設計書専用のブランチとworktreeを作り、`docs/ROADMAP.md`と設計書の「状態」節を「進行中」に更新する。
6. 実装と差分レビュー：`docs/lessons/README.md`の実装に関連する節を確かめ、設計書で区切った1フェーズずつ実装し、議論の相手に差分をレビューさせてからテスト等で検証してコミットする。
7. 測定と教訓：測定や診断が終わったら、その時点で`references/measurements.md`に従って測定記録を書く。作業中に生じた手戻りや障害の原因が解消したら、その時点で`references/lessons.md`の判断基準に照らし、今後の作業にも当てはまる規則を教訓の文書やテストおよび静的検査などの自動検査へ切り出す。
8. 完了と凍結：完了条件を満たしたら、`references/plans.md`の「完了時の移し替えと凍結」に従い、有効な仕様をdocコメントへ、設計判断をADRへ、手順を手引きへ移し、作業中に参照した教訓の節が実態に合うか見直す。設計書の「状態」節を完了かつ以後変更しない（凍結）旨の記述に書き換えて`docs/plans/archived/`へ移し、設計書内外の相対リンクと`docs/ROADMAP.md`の状態表および「現在地」節を同じコミットで更新する。
9. マージと後始末：利用者の明示の許可を得て主ブランチへマージし、作業用のworktreeとローカルブランチを削除する。

## 文書の執筆と推敲

文書の構成と表記は`references/overview.md`の「文書の書き方」に従い、日本語の技術文書では`japanese-tech-writing`スキルがあれば併用する。
`README.md`または`docs/`配下の文書を新規に執筆するか本文の段落を書き換えたら、コミット前に推敲役へ「初見の人間にとってわかりやすいか」と「不自然でAIっぽい表現はないか」の2観点で推敲を依頼し、意味、数値、典拠、および用語の定義を変えない指摘だけを採用する。
状態を表す語、日付、表や索引の行の更新、リンク先の修正、誤字の修正だけの変更と、雛形をコピーした直後の未編集ファイルは推敲の対象外とする。

## 雛形の導入

`docs/`の体系整備を求められたときは、対象リポジトリへ汎用規約の全文はコピーせず、索引とリポジトリ固有の規則だけを持つ最小限の雛形（`assets/scaffold/`）を導入する。

1. `python3 <スキルのディレクトリ>/scripts/scaffold.py --list`で導入するファイル一覧を出し、`<スキルのディレクトリ>/assets/agent-instructions-snippet.md`の追記案とあわせて利用者に示して許可を得る。依頼文で導入や追記がすでに許可されていれば、この確認は省く。
2. `python3 <スキルのディレクトリ>/scripts/scaffold.py <リポジトリのルート>`を実行する。既存パスと衝突して失敗した場合は、既存ファイルを読み、規則の取り込み方を利用者と決めてから手動で編集する。
3. コピーした文書にある`<プロジェクト名>`、`<主ブランチ>`、`<先行実装>`（該当がなければ「なし」など）、および`<リポジトリ名>`の4項目を、山括弧ごとリポジトリの実情に合う値へ置き換える。特定できない項目だけを利用者に尋ねる。これら4項目以外の記入例（たとえば`<ブランチ名>`や`<設計書名>`）に付いている山括弧は書き換えずにそのまま残す。
4. リポジトリの`AGENTS.md`または`CLAUDE.md`に`assets/agent-instructions-snippet.md`の内容を追記する。

## 許可と決定の帰属

利用者の依頼文で明示された操作は、承認済みとしてそのまま実行する。
依頼で明示されていない設計書の起案、実装への着手、worktreeの作成、長時間を要するデータ生成や学習や測定などの重い処理、既存規約ファイルの上書き、および主ブランチへのマージは、独断で進めずに変更範囲や所要時間の見込みを示して利用者の指示を待つ。
「やってみたい」は着手の許可ではない。

文書には決定した主体を区別して書く。
利用者が確定した決定事項だけを「利用者の決定」と記し、利用者の希望、主エージェント自身の推論、および委任先の提案を利用者の決定として書かない。
