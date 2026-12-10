# 開発ロードマップ

本書は、logsumの各マイルストーンの状態と次の計画を一覧する。
更新と上書きの規則は`docs-driven-dev`スキルの`references/roadmap.md`に従う。
このスキルを導入していない環境では、公開リポジトリ[`docs-driven-dev`](https://github.com/stepney141/docs-driven-dev)の`references/roadmap.md`を参照する。

## マイルストーン状態表

| マイルストーン | 設計書 | 状態 | 完了日 |
|---|---|---|---|
| 分位点の出力 | [plans/archived/quantile-output.md](plans/archived/quantile-output.md) | 完了（採用） | 2026年11月10日 |
| JSON Linesの出力 | [plans/json-output.md](plans/json-output.md) | 進行中 | |

## 現在地

### JSON Linesの出力

監視基盤からlogsumの結果を読みたいという要望を受けて、`--format json`でJSON Linesを出力する作業が[設計書](plans/json-output.md)で進行中である。
フェーズ1と2を終え、残りは完了の処理である。
