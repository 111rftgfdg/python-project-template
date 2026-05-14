#!/usr/bin/env python3
"""
Pre-commit hook: 检查 Markdown 文件中的 TODO/FIXME 格式。
要求：TODO[#] 或 FIXME[#]（编号为数字）
禁止：TODO / FIXME（无编号）
"""
import re
import sys
from pathlib import Path

TODO_RE = re.compile(r"\b(TODO|FIXME)\b(?!\s*\[)", re.IGNORECASE)
VALID_RE = re.compile(r"\b(TODO|FIXME)\s*#\s*(\d+)\b", re.IGNORECASE)


def check_file(path: str) -> list[str]:
    """返回格式错误的行列表"""
    errors = []
    try:
        content = Path(path).read_text(encoding="utf-8")
    except Exception as e:
        print(f"[precommit-check-md] 无法读取 {path}: {e}", file=sys.stderr)
        return errors

    for i, line in enumerate(content.splitlines(), 1):
        if TODO_RE.search(line) and not VALID_RE.search(line):
            errors.append(f"  {path}:{i} — {line.strip()}")

    return errors


def main(argv: list[str] | None = None) -> int:
    if argv is None:
        argv = sys.argv[1:]

    if not argv:
        print("[precommit-check-md] 无文件需要检查", file=sys.stderr)
        return 0

    all_errors = []
    for path in argv:
        all_errors.extend(check_file(path))

    if all_errors:
        print("[precommit-check-md] 格式错误：TODO/FIXME 必须带编号！")
        print("正确格式: TODO[#123] / FIXME[#456]")
        print("错误示例: TODO:  / FIXME  / TODO[x]  ← x不是数字\n")
        for err in all_errors:
            print(err)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())