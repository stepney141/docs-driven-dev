# CSVとJSON Linesの一致の確認

## 目的

`--format json`の出力が`--format csv`と同じ値を持ち、既定の出力が0.3.0から変わらないことを確かめる。

## コマンドライン

```console
for f in tests/data/one.log tests/data/1k.log tests/data/1m.log; do
  logsum --format csv "$f" > csv.out
  logsum --format json "$f" > json.out
  python tools/compare_csv_jsonl.py csv.out json.out
  logsum "$f" | cmp - "baseline-0.3.0/$(basename "$f").csv"
done
```

## 対象

候補はコミット 9c1e0a7、基準はlogsum 0.3.0（コミット 4be1c09）。

## 環境

Ryzen 7 7840U、メモリ32 GB、Python 3.12.7。

## 結果

3本とも、CSVとJSON Linesの値は全行で一致した（1行、1,000行、および約100万行のログで、それぞれ1行、212行、および4,870行）。既定の出力は3本とも0.3.0とバイト単位で一致した。

## 結論

完了条件を満たした。
