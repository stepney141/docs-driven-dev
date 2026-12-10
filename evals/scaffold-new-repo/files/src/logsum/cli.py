"""アクセスログを集計してCSVで出力する。"""

import csv
import statistics
import sys
from collections import defaultdict


def parse(path):
    """Combined Log Formatの末尾に応答時間（ミリ秒）を足した行を読み、(パス, 応答時間)を返す。"""
    with open(path) as f:
        for line in f:
            parts = line.split('"')
            request = parts[1].split()
            yield request[1], float(line.rsplit(" ", 1)[1])


def summarize(rows):
    by_path = defaultdict(list)
    for path, ms in rows:
        by_path[path].append(ms)
    for path, values in sorted(by_path.items()):
        q = statistics.quantiles(values, n=100) if len(values) > 1 else [values[0]] * 99
        yield path, len(values), q[49], q[94], q[98]


def main():
    writer = csv.writer(sys.stdout)
    writer.writerow(["path", "count", "p50_ms", "p95_ms", "p99_ms"])
    for row in summarize(parse(sys.argv[1])):
        writer.writerow(row)


if __name__ == "__main__":
    main()
