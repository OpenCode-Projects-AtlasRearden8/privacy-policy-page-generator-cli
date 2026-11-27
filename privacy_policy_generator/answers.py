"""Answer loading, normalisation, and validation."""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path
from typing import Any, Dict, Iterable, List

from privacy_policy_generator.catalog import (
    DATA_TYPES,
    PRODUCT_TYPES,
    RIGHTS_REGIONS,
    SERVICES,
)

ENTITY_TYPES = {
    "individual": "an individual",
    "sole_proprietor": "a sole proprietor",
    "llc": "a limited liability company",
    "corporation": "a corporation",
    "partnership": "a partnership",
    "nonprofit": "a nonprofit organisation",
}

REQUIRED_TEXT = ("site_name", "owner_name", "contact_email")

DEFAULTS: Dict[str, Any] = {
    "site_name": "",
    "site_url": "",
    "owner_name": "",
    "entity_type": "individual",
    "entity_name": "",
    "contact_email": "",
    "jurisdiction": "the United States",
    "effective_date": "",
    "data_collected": ["newsletter_email", "contact_form", "server_logs"],
    "services": ["github_pages"],
    "sells_products": False,
    "product_types": [],
    "children": False,
    "retention_notes": "",
    "rights_regions": ["gdpr", "ccpa"],
    "custom_notes": "",
}

LIST_FIELDS = (
    "data_collected",
    "services",
    "product_types",
    "rights_regions",
)

BOOL_FIELDS = ("sells_products", "children")


class AnswerError(ValueError):
    """Raised when the supplied answers cannot produce a sensible policy."""


def _as_list(value: Any, field: str) -> List[str]:
    if value is None:
        return []
    if isinstance(value, str):
        items = [part.strip() for part in value.split(",")]
        return [item for item in items if item]
    if isinstance(value, (list, tuple)):
        return [str(item).strip() for item in value if str(item).strip()]
    raise AnswerError(f"{field} must be a list or a comma-separated string")


def _as_bool(value: Any, field: str) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        lowered = value.strip().lower()
        if lowered in {"yes", "y", "true", "1"}:
            return True
        if lowered in {"no", "n", "false", "0", ""}:
            return False
    raise AnswerError(f"{field} must be yes or no")


def normalize_answers(raw: Dict[str, Any]) -> Dict[str, Any]:
    """Merge defaults, coerce list and boolean fields, and trim strings."""
    if not isinstance(raw, dict):
        raise AnswerError("answers must be a JSON object")

    answers = dict(DEFAULTS)
    for key, value in raw.items():
        if key in answers:
            answers[key] = value

    for field in LIST_FIELDS:
        answers[field] = _as_list(answers.get(field), field)
    for field in BOOL_FIELDS:
        answers[field] = _as_bool(answers.get(field), field)

    for key in answers:
        if key in LIST_FIELDS or key in BOOL_FIELDS:
            continue
        value = answers[key]
        answers[key] = "" if value is None else str(value).strip()

    if not answers["effective_date"]:
        answers["effective_date"] = date.today().isoformat()

    if not answers["entity_name"]:
        answers["entity_name"] = answers["owner_name"]

    if not answers["jurisdiction"]:
        answers["jurisdiction"] = DEFAULTS["jurisdiction"]

    return answers


def validate_answers(answers: Dict[str, Any]) -> None:
    """Raise AnswerError with a readable message when an answer is unusable."""
    problems: List[str] = []

    for field in REQUIRED_TEXT:
        if not answers.get(field):
            problems.append(f"{field} cannot be empty")

    email = answers.get("contact_email", "")
    if email and ("@" not in email or email.startswith("@") or email.endswith("@")):
        problems.append("contact_email must look like an email address")

    if answers.get("entity_type") not in ENTITY_TYPES:
        problems.append(
            "entity_type must be one of: " + ", ".join(sorted(ENTITY_TYPES))
        )

    _check_keys(answers.get("data_collected", []), DATA_TYPES, "data_collected", problems)
    _check_keys(answers.get("services", []), SERVICES, "services", problems)
    _check_keys(
        answers.get("product_types", []), PRODUCT_TYPES, "product_types", problems
    )
    _check_keys(
        answers.get("rights_regions", []), RIGHTS_REGIONS, "rights_regions", problems
    )

    try:
        date.fromisoformat(answers.get("effective_date", ""))
    except (TypeError, ValueError):
        problems.append("effective_date must use the YYYY-MM-DD format")

    if answers.get("sells_products") and not answers.get("product_types"):
        problems.append("product_types cannot be empty when sells_products is true")

    if problems:
        raise AnswerError("; ".join(problems))


def _check_keys(
    values: Iterable[str], catalog: Dict[str, Any], field: str, problems: List[str]
) -> None:
    unknown = sorted(set(values) - set(catalog))
    if unknown:
        problems.append(
            f"{field} contains unknown values: {', '.join(unknown)} "
            f"(allowed: {', '.join(sorted(catalog))})"
        )


def load_answers(path: Path) -> Dict[str, Any]:
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise AnswerError(f"answers file not found: {path}")
    except json.JSONDecodeError as exc:
        raise AnswerError(f"answers file is not valid JSON: {exc}")
    answers = normalize_answers(raw)
    validate_answers(answers)
    return answers
