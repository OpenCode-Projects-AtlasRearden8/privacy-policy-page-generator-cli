import json
from pathlib import Path

import pytest

from privacy_policy_generator.answers import (
    AnswerError,
    load_answers,
    normalize_answers,
    validate_answers,
)

FIXTURE = Path(__file__).parent / "fixtures" / "sample_answers.json"


def load_fixture():
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


def test_normalize_fills_effective_date_and_entity_name():
    answers = normalize_answers(
        {
            "site_name": "Small Notes",
            "owner_name": "Sam Reed",
            "contact_email": "sam@smallnotes.test",
        }
    )
    assert answers["effective_date"]
    assert answers["entity_name"] == "Sam Reed"
    assert answers["jurisdiction"] == "the United States"


def test_normalize_parses_comma_strings_and_yes_no():
    answers = normalize_answers(
        {
            "site_name": "Small Notes",
            "owner_name": "Sam Reed",
            "contact_email": "sam@smallnotes.test",
            "data_collected": "newsletter_email, contact_form",
            "services": "github_pages",
            "rights_regions": "gdpr",
            "sells_products": "yes",
            "product_types": "ebook",
            "children": "no",
        }
    )
    assert answers["data_collected"] == ["newsletter_email", "contact_form"]
    assert answers["services"] == ["github_pages"]
    assert answers["sells_products"] is True
    assert answers["children"] is False


def test_validate_rejects_missing_required_fields():
    answers = normalize_answers({"effective_date": "2026-01-01"})
    with pytest.raises(AnswerError) as exc:
        validate_answers(answers)
    message = str(exc.value)
    assert "site_name cannot be empty" in message
    assert "owner_name cannot be empty" in message
    assert "contact_email cannot be empty" in message


def test_validate_rejects_bad_email():
    answers = normalize_answers(
        {
            "site_name": "Small Notes",
            "owner_name": "Sam Reed",
            "contact_email": "not-an-email",
        }
    )
    with pytest.raises(AnswerError, match="contact_email"):
        validate_answers(answers)


def test_validate_rejects_unknown_data_type():
    answers = normalize_answers(
        {
            "site_name": "Small Notes",
            "owner_name": "Sam Reed",
            "contact_email": "sam@smallnotes.test",
            "data_collected": ["fingerprints"],
        }
    )
    with pytest.raises(AnswerError, match="fingerprints"):
        validate_answers(answers)


def test_validate_requires_product_type_when_selling():
    answers = normalize_answers(
        {
            "site_name": "Small Notes",
            "owner_name": "Sam Reed",
            "contact_email": "sam@smallnotes.test",
            "sells_products": True,
            "product_types": [],
        }
    )
    with pytest.raises(AnswerError, match="product_types"):
        validate_answers(answers)


def test_validate_rejects_bad_effective_date():
    answers = normalize_answers(
        {
            "site_name": "Small Notes",
            "owner_name": "Sam Reed",
            "contact_email": "sam@smallnotes.test",
            "effective_date": "November 27, 2026",
        }
    )
    with pytest.raises(AnswerError, match="effective_date"):
        validate_answers(answers)


def test_load_answers_reads_fixture():
    answers = load_answers(FIXTURE)
    assert answers["site_name"] == "Maple & Circuit"
    assert answers["sells_products"] is True


def test_load_answers_reports_missing_file(tmp_path):
    with pytest.raises(AnswerError, match="not found"):
        load_answers(tmp_path / "missing.json")


def test_load_answers_reports_bad_json(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text("{not json", encoding="utf-8")
    with pytest.raises(AnswerError, match="not valid JSON"):
        load_answers(path)
