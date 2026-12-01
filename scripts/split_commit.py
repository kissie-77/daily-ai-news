#!/usr/bin/env python3
"""把一份写好的 morning.md 终稿按真实增量拆分成多次提交。

用法（在仓库根目录运行）：
    python3 scripts/split_commit.py --date YYYY-MM-DD --commits C --file /tmp/morning-YYYY-MM-DD.md

规则（见交接手册）：
- C=1 时：写入全文、更新 README，一次提交「AI 新闻 $D」。
- C>1 时：把终稿按行拆成真实增量（标题行、摘要段、来源行等），
  前面 C-1 次（或更少）提交逐次追加内容，最后一次调用
  scripts/build_readme.py 并提交「AI 新闻 $D · 更新目录」。
- 可拆单元不足时，实际提交数可以少于 C，禁止空提交、禁止造假新闻。
- 提交身份固定为 kissie-77 / noreply 邮箱（否则可能不计贡献图），
  通过 GIT_AUTHOR_* / GIT_COMMITTER_* 环境变量写入，不篡改历史时间。
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GIT_NAME = "kissie-77"
GIT_EMAIL = "244747203+kissie-77@users.noreply.github.com"


def git_env() -> dict:
    env = dict(os.environ)
    env["GIT_AUTHOR_NAME"] = GIT_NAME
    env["GIT_AUTHOR_EMAIL"] = GIT_EMAIL
    env["GIT_COMMITTER_NAME"] = GIT_NAME
    env["GIT_COMMITTER_EMAIL"] = GIT_EMAIL
    return env


def run(cmd: list[str], env: dict) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=ROOT, env=env, text=True,
                          capture_output=True)


def commit_if_changed(message: str, env: dict) -> bool:
    """有改动才提交；无改动返回 False（不造空提交）。"""
    status = run(["git", "status", "--porcelain"], env)
    if status.returncode != 0:
        raise SystemExit(f"git status 失败：{status.stderr.strip()}")
    if not status.stdout.strip():
        print(f"跳过空提交：{message}")
        return False
    result = run(["git", "commit", "-m", message], env)
    if result.returncode != 0:
        raise SystemExit(f"git commit 失败：{result.stderr.strip()}")
    print(f"已提交：{message}")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="拆分提交 morning.md")
    parser.add_argument("--date", required=True, help="日期，如 2026-12-01")
    parser.add_argument("--commits", required=True, type=int,
                        help="目标提交次数 C")
    parser.add_argument("--file", required=True, help="终稿文件路径")
    args = parser.parse_args()

    date = args.date
    target = max(1, args.commits)
    draft_path = Path(args.file)
    if not draft_path.is_file():
        raise SystemExit(f"终稿文件不存在：{draft_path}")
    draft_text = draft_path.read_text(encoding="utf-8")
    if not draft_text.endswith("\n"):
        draft_text += "\n"

    year, month, _day = date.split("-")
    target_path = ROOT / year / month / f"{date}" / "morning.md"
    target_path.parent.mkdir(parents=True, exist_ok=True)
    env = git_env()

    # 拆分单元：终稿中每个非空行就是一个真实增量。
    units = [line for line in draft_text.splitlines() if line.strip()]

    if target == 1:
        target_path.write_text(draft_text, encoding="utf-8")
        run([sys.executable, "scripts/build_readme.py"], env).check_returncode()
        run(["git", "add", "-A"], env).check_returncode()
        commit_if_changed(f"AI 新闻 {date}", env)
        print("实际提交数：1")
        return 0

    # C > 1：内容提交数 = min(C-1, 单元数)，再加最后一次 README 提交。
    content_count = min(target - 1, len(units))
    if content_count <= 0:
        raise SystemExit("终稿没有可拆分的内容单元")

    # 把单元尽量均匀地分给各次内容提交，每次至少 1 个单元。
    chunks: list[list[str]] = []
    base, extra = divmod(len(units), content_count)
    idx = 0
    for i in range(content_count):
        size = base + (1 if i < extra else 0)
        chunks.append(units[idx:idx + size])
        idx += size

    made = 0
    written: list[str] = []
    total_planned = content_count + 1  # + README 提交
    for i, chunk in enumerate(chunks):
        written.extend(chunk)
        # 最后一次内容提交写回终稿原文，保证最终文件与终稿完全一致。
        if i == len(chunks) - 1:
            target_path.write_text(draft_text, encoding="utf-8")
        else:
            target_path.write_text("\n\n".join(written) + "\n", encoding="utf-8")
        run(["git", "add", str(target_path.relative_to(ROOT))], env).check_returncode()
        if commit_if_changed(f"AI 新闻 {date}（{i + 1}/{total_planned}）", env):
            made += 1

    # 最后一次：重建 README 并单独提交。
    result = run([sys.executable, "scripts/build_readme.py"], env)
    if result.returncode != 0:
        raise SystemExit(f"build_readme.py 失败：{result.stderr.strip()}")
    run(["git", "add", "-A"], env).check_returncode()
    if commit_if_changed(f"AI 新闻 {date} · 更新目录", env):
        made += 1
        total_planned = made

    print(f"目标提交数：{target}，实际提交数：{made}（单元不足时少于目标是允许的）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
