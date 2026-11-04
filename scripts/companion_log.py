#!/usr/bin/env python3
"""
ai_log.py - append one AI interaction to logs/ai_use_log.md

Run from the project root:   python ai_log.py
Creates the logs/ folder and the table header if they don't exist yet.
Keeps asking until you press Enter on an empty Tool prompt, so you can
log several interactions in one sitting.
"""

from datetime import date
from pathlib import Path

LOG_FILE = Path(__file__).resolve().parent / "logs" / "ai_use_log.md"

HEADER = (
    "# AI Use Log\n\n"
    "| Date | Tool | Purpose | Stage | What I did with the output |\n"
    "|------|------|---------|-------|----------------------------|\n"
)

STAGES = [
    "Planning",
    "Setup",
    "Coding",
    "Debugging",
    "Writing",
    "Grammar check",
    "Slides",
]


def clean(text):
    """Keep the Markdown table intact: no pipes or newlines inside a cell."""
    return text.replace("|", "/").replace("\n", " ").strip()


def ask(prompt, default=""):
    suffix = f" [{default}]" if default else ""
    answer = input(f"{prompt}{suffix}: ").strip()
    return answer or default


def ask_stage():
    print("Stage options: " + ", ".join(f"{i}={s}" for i, s in enumerate(STAGES, 1)))
    answer = input("Stage (number or your own text): ").strip()
    if answer.isdigit() and 1 <= int(answer) <= len(STAGES):
        return STAGES[int(answer) - 1]
    return answer


def main():
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not LOG_FILE.exists():
        LOG_FILE.write_text(HEADER, encoding="utf-8")

    print("=== AI Use Log Entry === (empty Tool = quit)")
    while True:
        tool = ask("\nTool (e.g. Claude)")
        if not tool:
            break
        today = ask("Date", str(date.today()))
        purpose = ask("Purpose")
        stage = ask_stage()
        outcome = ask("What I did with the output")

        row = (
            "| "
            + " | ".join(clean(x) for x in (today, tool, purpose, stage, outcome))
            + " |\n"
        )
        with LOG_FILE.open("a", encoding="utf-8") as f:
            f.write(row)
        print(f"Saved to {LOG_FILE}")


if __name__ == "__main__":
    main()
