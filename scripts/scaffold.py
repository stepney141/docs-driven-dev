#!/usr/bin/env python3
"""docs/を中心にした開発の雛形をリポジトリへ写す。

写す先に同名のファイルが1つでもあれば、何も写さずに衝突を列挙して終了コード1で失敗する。
既存の規約をどう取り込むかは機械的に決められないので、上書きも部分的な写しもしない。
"""

import argparse
import shutil
import sys
from pathlib import Path

SCAFFOLD = Path(__file__).resolve().parent.parent / "assets" / "scaffold"


def scaffold_files() -> list[Path]:
    return sorted(p.relative_to(SCAFFOLD) for p in SCAFFOLD.rglob("*") if p.is_file())


def find_conflicts(repo: Path, files: list[Path]) -> list[str]:
    issues: list[str] = []
    checked_dirs: set[Path] = set()
    for rel in files:
        for parent_rel in reversed(rel.parents):
            if parent_rel == Path(".") or parent_rel in checked_dirs:
                continue
            checked_dirs.add(parent_rel)
            target_dir = repo / parent_rel
            if target_dir.is_symlink() or (target_dir.exists() and not target_dir.is_dir()):
                issues.append(f"{parent_rel} (ディレクトリではない既存パス)")
        dest = repo / rel
        if dest.exists() or dest.is_symlink():
            issues.append(str(rel))
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("repo", nargs="?", type=Path, help="雛形を写すリポジトリの根")
    group.add_argument("--list", action="store_true", help="写すファイルの一覧を出して終わる")
    args = parser.parse_args()

    files = scaffold_files()
    if args.list:
        for rel in files:
            print(rel)
        return 0

    repo: Path = args.repo
    if not repo.is_dir():
        print(f"error: {repo} はディレクトリではない", file=sys.stderr)
        return 1

    conflicts = find_conflicts(repo, files)
    if conflicts:
        print("error: 次のパスが既にあるか衝突するため、何も写さなかった", file=sys.stderr)
        for item in conflicts:
            print(f"  {item}", file=sys.stderr)
        return 1

    for rel in files:
        dest = repo / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(SCAFFOLD / rel, dest)
        print(f"created {rel}")
    targets = " ".join(str(repo / rel) for rel in files)
    print("4つの山括弧の欄（<プロジェクト名>、<主ブランチ>、<先行実装>、<リポジトリ名>）を埋めること。残りは次で探せる:")
    print(f"  grep -n '<プロジェクト名>\\|<主ブランチ>\\|<先行実装>\\|<リポジトリ名>' {targets}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
