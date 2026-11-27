from pathlib import Path

from privacy_policy_generator.checklist import build_checklist, render_checklist
from privacy_policy_generator.policy import build_policy, render_html, render_markdown

SNAPSHOTS = Path(__file__).parent / "snapshots"


def test_markdown_snapshot(answers):
    actual = render_markdown(build_policy(answers))
    expected = (SNAPSHOTS / "sample_policy.md").read_text(encoding="utf-8")
    assert actual == expected


def test_html_snapshot(answers):
    actual = render_html(build_policy(answers))
    expected = (SNAPSHOTS / "sample_policy.html").read_text(encoding="utf-8")
    assert actual == expected


def test_checklist_snapshot(answers):
    actual = render_checklist(answers, build_checklist(answers))
    expected = (SNAPSHOTS / "sample_checklist.md").read_text(encoding="utf-8")
    assert actual == expected
