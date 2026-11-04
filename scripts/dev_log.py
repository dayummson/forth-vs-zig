#!/usr/bin/env python3
"""
dev_log.py - append one work-session entry to logs/dev_log.md

Run from the project root:   python dev_log.py
Creates the logs/ folder and the file if they don't exist yet.
"""

from datetime import date
from pathlib import Path

LOG_FILE = Path(__file__).resolve().parent / "logs" / "dev_log.md"


def ask(prompt, default=""):
    """Ask a single-line question. Blank answer returns the default."""
    suffix = f" [{default}]" if default else ""
    answer = input(f"{prompt}{suffix}: ").strip()
    return answer or default


def ask_minutes(prompt):
    """Ask for minutes as a whole number. Blank or invalid counts as 0."""
    answer = input(f"{prompt} (minutes): ").strip()
    return int(answer) if answer.isdigit() else 0


def ask_list(prompt):
    """Ask for several lines. Press Enter on an empty line to finish."""
    print(f"{prompt} (one per line, empty line to finish)")
    items = []
    while True:
        line = input("  - ").strip()
        if not line:
            break
        items.append(line)
    return items


def format_minutes(total):
    hours, mins = divmod(total, 60)
    if hours:
        return f"{hours}h {mins}m"
    return f"{mins}m"


def main():
    print("=== Dev Log Entry ===")
    today = ask("Date", str(date.today()))
    language = ask("Language (Forth / Zig / Both)", "Forth")
    program = ask("Program (e.g. 01_recursion)")

    writing = ask_minutes("Time spent writing")
    debugging = ask_minutes("Time spent debugging")
    total = writing + debugging

    built = ask("What I built")
    broke = ask_list("What broke")
    surprises = ask("Surprises")
    evidence = ask("Evidence saved (e.g. screenshots/forth_underflow.png)")
    questions = ask("Open questions")

    lines = [
        f"## {today} | {language} | {program}",
        "",
        f"**Time spent:** {format_minutes(total)} "
        f"(writing: {format_minutes(writing)}, debugging: {format_minutes(debugging)})",
        f"**What I built:** {built}",
        "**What broke:**",
    ]
    if broke:
        lines += [f"- {item}" for item in broke]
    else:
        lines.append("- Nothing this session")
    lines += [
        f"**Surprises:** {surprises}",
        f"**Evidence saved:** {evidence}",
        f"**Open questions:** {questions}",
        "",
        "---",
        "",
    ]

    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not LOG_FILE.exists():
        LOG_FILE.write_text("# Development Log\n\n", encoding="utf-8")
    with LOG_FILE.open("a", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"\nSaved to {LOG_FILE}")


if __name__ == "__main__":
    main()