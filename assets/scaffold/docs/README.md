# 開発ドキュメントの構成

<プロジェクト名>の開発ドキュメントの汎用書式とライフサイクルは[`docs-driven-dev`](https://github.com/stepney141/docs-driven-dev)に従う。
`docs/`直下に置くファイルは本書と[ROADMAP.md](ROADMAP.md)の2つだけとし、各ディレクトリの`README.md`には索引、用語、および<プロジェクト名>に固有の規則だけを置く。

進捗の正は[ROADMAP.md](ROADMAP.md)の状態表、仕様の正はコードとそのdocコメント、設計判断の正は[adr/](adr/README.md)のADRである。

| ディレクトリ | 置く文書 |
|---|---|
| [plans/](plans/README.md) | 作業を進めるための一時的な設計書。完了時に有効な内容をdocコメント、ADR、および手引きへ移して凍結し、`plans/archived/`へ移す。 |
| [adr/](adr/README.md) | 設計判断の記録（ADR）。1決定1ファイルで置き、置き換えられた旧ADRは`adr/archive/`へ移す。 |
| `measurements/` | 性能、速度、品質などの測定と診断の記録。設計書ごとの`<設計書名>/`または単発用の`adhoc/`に置く。 |
| [lessons/](lessons/README.md) | 作業で詰まった箇所から得た汎用的な教訓。1教訓1ファイルで置く。 |
| [guides/](guides/README.md) | 人間とエージェントが手順どおりに実行する手引き。 |
| `audits/` | ある時点のコード、テスト、データ、または文書を対象にした監査報告と原因調査報告。作成後は凍結する。 |
| [research/](research/README.md) | 他の実装、論文、および公開の記録を調べた先行研究の調査メモ。 |
| [proposals/](proposals/README.md) | 調査メモや監査報告を根拠に、試す候補と順序を示す提案。決着したら`proposals/archived/`へ移す。 |
