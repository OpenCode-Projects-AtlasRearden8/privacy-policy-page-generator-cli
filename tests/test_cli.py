import json
from pathlib import Path

from privacy_policy_generator.cli import main

FIXTURE = Path(__file__).parent / "fixtures" / "sample_answers.json"


def test_cli_generates_all_files(tmp_path, capsys):
    out = tmp_path / "out"
    code = main(["--config", str(FIXTURE), "--out-dir", str(out)])
    assert code == 0
    assert (out / "privacy-policy.md").is_file()
    assert (out / "privacy-policy.html").is_file()
    assert (out / "verification-checklist.md").is_file()
    assert not (out / "answers.json").exists()
    printed = capsys.readouterr().out
    assert "Wrote" in printed
    assert "privacy-policy.md" in printed


def test_cli_save_answers(tmp_path):
    out = tmp_path / "out"
    code = main(
        ["--config", str(FIXTURE), "--out-dir", str(out), "--save-answers"]
    )
    assert code == 0
    saved = json.loads((out / "answers.json").read_text(encoding="utf-8"))
    assert saved["site_name"] == "Maple & Circuit"
    assert saved["sells_products"] is True


def test_cli_print_markdown(tmp_path, capsys):
    out = tmp_path / "out"
    code = main(
        ["--config", str(FIXTURE), "--out-dir", str(out), "--print"]
    )
    assert code == 0
    printed = capsys.readouterr().out
    assert "# Privacy Policy for Maple & Circuit" in printed


def test_cli_invalid_config_returns_two(tmp_path, capsys):
    bad = tmp_path / "bad.json"
    bad.write_text(
        json.dumps(
            {
                "site_name": "Small Notes",
                "owner_name": "Sam Reed",
                "contact_email": "bad-email",
            }
        ),
        encoding="utf-8",
    )
    code = main(["--config", str(bad), "--out-dir", str(tmp_path / "out")])
    assert code == 2
    assert "contact_email" in capsys.readouterr().err


def test_cli_missing_config_returns_two(tmp_path, capsys):
    code = main(
        ["--config", str(tmp_path / "missing.json"), "--out-dir", str(tmp_path)]
    )
    assert code == 2
    assert "not found" in capsys.readouterr().err


def test_cli_outputs_are_offline(tmp_path):
    out = tmp_path / "out"
    assert main(["--config", str(FIXTURE), "--out-dir", str(out)]) == 0
    page = (out / "privacy-policy.html").read_text(encoding="utf-8")
    assert "<script" not in page
    assert "<link" not in page
