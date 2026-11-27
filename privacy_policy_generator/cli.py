"""Command-line entry point."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import List, Optional

from privacy_policy_generator import __version__
from privacy_policy_generator.answers import AnswerError, load_answers
from privacy_policy_generator.checklist import build_checklist, render_checklist
from privacy_policy_generator.interview import run_interview
from privacy_policy_generator.policy import build_policy, render_html, render_markdown

OUTPUT_FILES = {
    "policy_md": "privacy-policy.md",
    "policy_html": "privacy-policy.html",
    "checklist": "verification-checklist.md",
    "answers": "answers.json",
}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="privacy-policy-generator",
        description=(
            "Interview yourself about a small static site or author business "
            "and generate a plain-English privacy policy in Markdown and HTML, "
            "plus a verification checklist. Runs fully offline."
        ),
    )
    parser.add_argument(
        "-c",
        "--config",
        metavar="ANSWERS.json",
        help="read answers from a JSON file instead of asking questions",
    )
    parser.add_argument(
        "-o",
        "--out-dir",
        metavar="DIR",
        default="privacy-output",
        help="folder for the generated files (default: privacy-output)",
    )
    parser.add_argument(
        "--save-answers",
        action="store_true",
        help="also write the answers used to answers.json in the output folder",
    )
    parser.add_argument(
        "--print",
        dest="print_markdown",
        action="store_true",
        help="print the Markdown policy to the terminal as well as writing files",
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )
    return parser


def _write(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")


def run(args: argparse.Namespace) -> int:
    if args.config:
        answers = load_answers(Path(args.config))
    else:
        try:
            answers = run_interview()
        except EOFError:
            print(
                "\nNo answers were entered. Re-run with --config ANSWERS.json "
                "for a non-interactive run.",
                file=sys.stderr,
            )
            return 2

    policy = build_policy(answers)
    groups = build_checklist(answers)
    markdown = render_markdown(policy)
    html = render_html(policy)
    checklist = render_checklist(answers, groups)

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    _write(out_dir / OUTPUT_FILES["policy_md"], markdown)
    _write(out_dir / OUTPUT_FILES["policy_html"], html)
    _write(out_dir / OUTPUT_FILES["checklist"], checklist)
    if args.save_answers:
        _write(
            out_dir / OUTPUT_FILES["answers"],
            json.dumps(answers, indent=2, sort_keys=True) + "\n",
        )

    print(f"Wrote {out_dir / OUTPUT_FILES['policy_md']}")
    print(f"Wrote {out_dir / OUTPUT_FILES['policy_html']}")
    print(f"Wrote {out_dir / OUTPUT_FILES['checklist']}")
    if args.save_answers:
        print(f"Wrote {out_dir / OUTPUT_FILES['answers']}")
    print("Review the policy and work through the checklist before publishing.")

    if args.print_markdown:
        print()
        print(markdown)

    return 0


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return run(args)
    except AnswerError as exc:
        print(f"Answer error: {exc}", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print("\nCancelled.", file=sys.stderr)
        return 130
    except OSError as exc:
        print(f"File error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
