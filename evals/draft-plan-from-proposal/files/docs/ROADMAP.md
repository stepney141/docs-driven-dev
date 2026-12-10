# 開発ロードマップ

本書は、logsumの各マイルストーンの状態と次の計画を一覧する。
更新と上書きの規則は`docs-driven-dev`スキルの`references/roadmap.md`に従う。
このスキルを導入していない環境では、公開リポジトリ[`docs-driven-dev`](https://github.com/stepney141/docs-driven-dev)の`references/roadmap.md`を参照する。

## マイルストーン状態表

| マイルストーン | 設計書 | 状態 | 完了日 |
|---|---|---|---|
| 分位点の出力 | [plans/archived/quantile-output.md](plans/archived/quantile-output.md) | 完了（採用） | 2026年11月10日 |

## 現在地

### 集計の高速化

大きなアクセスログの集計を速くする候補が[提案](proposals/parse-speedup-candidates.md)にある。
解析結果のディスクキャッシュを最初に勧めており、起案は利用者の選択を待つ。
