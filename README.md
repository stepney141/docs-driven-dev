# docs-driven-dev

`docs-driven-dev`は、`docs/`に開発の判断と経過を分けて残し、文書の種別（設計書、ADR、提案など）ごとに定めた手順で作業の順序を決めるための汎用規約兼エージェントスキル（[Agent Skills](https://agentskills.io)形式）である。

## 基本原則

正式な情報の置き場（正）を次の3つに分け、重複保守による記述の陳腐化を防ぐ。

- 進捗の正：`docs/ROADMAP.md`の状態表
- 仕様の正：ソースコードとそのドキュメントコメント（docコメント）
- 設計判断の正：`docs/adr/`のADR（Architecture Decision Record、設計判断の記録）

`docs/plans/`に置く設計書は、1つのマイルストーンを進めるための一時的な計画書である。
マイルストーンの完了時に、今後も有効な仕様をdocコメントへ、方式選択の理由と棄却した代案をADRへ、操作手順を`docs/guides/`の手引きへ移したうえで、設計書自体は以後の更新を止めて凍結し、`docs/plans/archived/`へ移す。

この規約を導入する各リポジトリの`docs/*/README.md`（分類ごとのサブディレクトリに置く`README.md`）および`CONTRIBUTING.md`には、本リポジトリの汎用規約を重複してコピーせず、索引、用語、およびそのリポジトリに固有の追加規則だけを置く。

## 規約一覧

作業全体の流れは[SKILL.md](SKILL.md)に、種別ごとの書式と運用規則は`references/`に置く。

| 文書 | 定める内容 |
|---|---|
| [references/overview.md](references/overview.md) | `docs/`の8分類、分類の判定順、および文書の書き方 |
| [references/roadmap.md](references/roadmap.md) | `docs/ROADMAP.md`の状態表と「現在地」の更新規則 |
| [references/plans.md](references/plans.md) | 設計書の11個の節構成、進捗を表す状態語、記述の上書き規則、完了時の移し替えと凍結、およびレビュー |
| [references/adr.md](references/adr.md) | ADRの対象、ファイル名、5つの見出しからなるテンプレート、ステータス、および不変性 |
| [references/proposals.md](references/proposals.md) | 提案の役割、「候補の扱い」の4つの状態、および決着時の凍結 |
| [references/research.md](references/research.md) | 先行研究の調査メモにおける一次資料の引用と更新規則 |
| [references/audits.md](references/audits.md) | 監査報告と原因調査報告の命名、構成、凍結、および索引 |
| [references/measurements.md](references/measurements.md) | 測定記録の配置、命名、および6つの見出しの順序 |
| [references/lessons.md](references/lessons.md) | 教訓として切り出す基準、4つの見出し、索引、および自動検査への昇格 |
| [references/guides.md](references/guides.md) | 手引きの責務とdocコメントとの分担 |
| [references/git-workflow.md](references/git-workflow.md) | トランクベース開発、設計書ごとのブランチとworktree、およびコミット規約 |

## エージェントスキルとしての導入

`~/.agents/skills/`を参照するツール（omp、Codexなど）向けのグローバルスキルとして導入すると、すべてのリポジトリから参照できる。
Claude CodeやAntigravity（`agy`）でも使う場合は、それぞれのグローバルスキルディレクトリへシンボリックリンクを作成する。

```console
git clone https://github.com/stepney141/docs-driven-dev.git ~/.agents/skills/docs-driven-dev

# Claude Code でも使う場合（~/.claude/skills がなければ事前に作成する）
ln -s ../../.agents/skills/docs-driven-dev ~/.claude/skills/docs-driven-dev

# Antigravity (agy) でも使う場合（~/.gemini/config/skills がなければ事前に作成する）
ln -s ../../../.agents/skills/docs-driven-dev ~/.gemini/config/skills/docs-driven-dev
```

新しいリポジトリへ最小限の雛形（索引と固有規則の枠）を導入するときは、`scripts/scaffold.py`を使う。
`--list`で導入されるファイルの一覧を確認し、対象リポジトリのパスを渡して雛形を配置する。

```console
python3 ~/.agents/skills/docs-driven-dev/scripts/scaffold.py --list
python3 ~/.agents/skills/docs-driven-dev/scripts/scaffold.py /path/to/repo
```
