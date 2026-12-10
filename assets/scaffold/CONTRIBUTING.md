# 開発の規約

## 開発ドキュメント

- `docs/`の文書構成、設計書、ADR、提案、調査メモ、監査報告、測定記録、教訓、手引き、およびROADMAPの汎用書式と運用は[`docs-driven-dev`](https://github.com/stepney141/docs-driven-dev)に従い、<プロジェクト名>に固有の規則と索引は[docs/README.md](docs/README.md)と各ディレクトリの`README.md`に置く。

## ブランチ、worktree、およびコミット

- 日常の開発は`<主ブランチ>`へのトランクベース開発とし、ブランチ、worktree、およびConventional Commitsの基底規約は[`docs-driven-dev`](https://github.com/stepney141/docs-driven-dev)に従う。
- 設計書を実装するときのworktreeは`../<リポジトリ名>.worktrees/<ブランチ名>`に作る。
