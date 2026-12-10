# 1.2 GBのアクセスログの集計時間

## 目的

logsum 0.3.0で大きなアクセスログを集計する時間と、その内訳を測る。

## コマンドライン

```console
python -m cProfile -o prof.out -m logsum.cli data/access-2026-11.log > /dev/null
```

## 対象

logsum 0.3.0（コミット 4be1c09）。

## 環境

Ryzen 7 7840U、メモリ32 GB、Python 3.12.7。ほかの重い処理は止めた。

## 結果

経過時間は214秒。`parse`の文字列分割が71%、`summarize`の分位点の計算が22%を占めた。入力は約900万行、1.2 GB。

## 結論

解析の時間が支配的であり、同じファイルの再解析を避ける余地が大きい。
