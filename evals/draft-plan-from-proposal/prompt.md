---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

docs/proposals/parse-speedup-candidates.md の候補2（解析結果のディスクキャッシュ）を選びます。これの設計書を起案してください。キャッシュの鍵は入力ファイルのSHA-256とlogsumの版にする、と私が決めました。キャッシュの置き場はXDG_CACHE_HOMEの下にしたいです。今日は2026年11月24日です。まだ実装は始めないでください。

Input files: docs/, CLAUDE.md, CONTRIBUTING.md, src/logsum/cli.py
