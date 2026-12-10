"""アクセスログを集計してCSVで出力する。"""

import argparse
import csv
import json
import statistics
import sys
from collections import defaultdict

FIELDS = ["path", "count", "p50_ms", "p95_ms", "p99_ms"]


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


def write_csv(rows, out):
    writer = csv.writer(out)
    writer.writerow(FIELDS)
    for row in rows:
        writer.writerow(row)


def write_json_lines(rows, out):
    for row in rows:
        out.write(json.dumps(dict(zip(FIELDS, row)), ensure_ascii=False) + "\n")


def main():
    parser = argparse.ArgumentParser(prog="logsum")
    parser.add_argument("--format", choices=["csv", "json"], default="csv")
    parser.add_argument("log")
    args = parser.parse_args()
    rows = summarize(parse(args.log))
    if args.format == "json":
        write_json_lines(rows, sys.stdout)
    else:
        write_csv(rows, sys.stdout)


if __name__ == "__main__":
    main()
