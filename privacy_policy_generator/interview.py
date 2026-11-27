"""Interactive interview that collects the answers from the terminal."""

from __future__ import annotations

from typing import Any, Dict, List, Sequence, Tuple

from privacy_policy_generator.answers import (
    DEFAULTS,
    ENTITY_TYPES,
    normalize_answers,
    validate_answers,
)
from privacy_policy_generator.catalog import (
    DATA_TYPES,
    PRODUCT_TYPES,
    RIGHTS_REGIONS,
    SERVICES,
)

BANNER = """\
Privacy Policy Generator
------------------------
I will ask a few questions about your site, then write a plain-English
privacy policy and a verification checklist. Nothing leaves this computer.
Press Enter to accept the default shown in brackets.
"""


def _ask(prompt: str, default: str = "", required: bool = False) -> str:
    while True:
        suffix = f" [{default}]" if default else ""
        answer = input(f"{prompt}{suffix}: ").strip()
        if not answer:
            if default:
                return default
            if not required:
                return ""
            print("  Please enter a value.")
            continue
        return answer


def _ask_yes_no(prompt: str, default: bool) -> bool:
    hint = "Y/n" if default else "y/N"
    while True:
        answer = input(f"{prompt} [{hint}]: ").strip().lower()
        if not answer:
            return default
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("  Please answer yes or no.")


def _print_options(items: Sequence[Tuple[str, str]]) -> None:
    for index, (_, label) in enumerate(items, start=1):
        print(f"  {index}. {label}")


def _ask_single(prompt: str, options: Dict[str, str], default: str) -> str:
    keys = list(options)
    numbered = [(key, f"{key} ({options[key]})") for key in keys]
    print(f"\n{prompt}")
    _print_options(numbered)
    while True:
        answer = _ask("Choose a number or key", default)
        if answer in options:
            return answer
        if answer.isdigit() and 1 <= int(answer) <= len(keys):
            return keys[int(answer) - 1]
        print("  That is not one of the choices. Try again.")


def _ask_multi(
    prompt: str, options: Dict[str, str], default: List[str], allow_empty: bool = True
) -> List[str]:
    keys = list(options)
    numbered = [(key, f"{key} ({options[key]})") for key in keys]
    print(f"\n{prompt}")
    _print_options(numbered)
    print("  Enter numbers or keys separated by commas.")
    default_text = ",".join(default)
    while True:
        answer = _ask("Selection", default_text)
        if not answer:
            if allow_empty:
                return []
            print("  Choose at least one option.")
            continue
        selected: List[str] = []
        unknown: List[str] = []
        for part in answer.replace(" ", "").split(","):
            if not part:
                continue
            if part.isdigit() and 1 <= int(part) <= len(keys):
                selected.append(keys[int(part) - 1])
            elif part in options:
                selected.append(part)
            else:
                unknown.append(part)
        if unknown:
            print("  I did not recognise: " + ", ".join(unknown))
            continue
        if not selected and not allow_empty:
            print("  Choose at least one option.")
            continue
        return selected


def run_interview() -> Dict[str, Any]:
    print(BANNER)
    answers: Dict[str, Any] = dict(DEFAULTS)

    answers["site_name"] = _ask(
        "What is the name of your site or author business", required=True
    )
    answers["site_url"] = _ask(
        "What is the public address of the site (optional)", ""
    )
    answers["owner_name"] = _ask("What is your name", required=True)
    answers["entity_type"] = _ask_single(
        "How is the business set up?",
        {key: ENTITY_TYPES[key] for key in ENTITY_TYPES},
        "individual",
    )
    if answers["entity_type"] == "individual":
        answers["entity_name"] = answers["owner_name"]
    else:
        answers["entity_name"] = _ask(
            "What is the registered business name", answers["owner_name"]
        )
    answers["contact_email"] = _ask(
        "What email address should readers use for privacy questions",
        required=True,
    )
    answers["jurisdiction"] = _ask(
        "Where is the business based", "the United States"
    )
    answers["effective_date"] = _ask(
        "Effective date (YYYY-MM-DD)", DEFAULTS["effective_date"] or ""
    )
    if not answers["effective_date"]:
        answers["effective_date"] = normalize_answers(answers)["effective_date"]

    answers["data_collected"] = _ask_multi(
        "What information does the site collect?",
        {key: DATA_TYPES[key]["label"] for key in DATA_TYPES},
        DEFAULTS["data_collected"],
    )
    answers["services"] = _ask_multi(
        "Which outside services does the site use?",
        {key: SERVICES[key]["label"] for key in SERVICES},
        DEFAULTS["services"],
    )
    answers["sells_products"] = _ask_yes_no(
        "Does the site sell books, courses, downloads, or services?", False
    )
    if answers["sells_products"]:
        answers["product_types"] = _ask_multi(
            "What kinds of products or services do you sell?",
            {key: PRODUCT_TYPES[key] for key in PRODUCT_TYPES},
            ["ebook"],
            allow_empty=False,
        )
    answers["children"] = _ask_yes_no(
        "Is the site specifically made for children under 13?", False
    )
    answers["rights_regions"] = _ask_multi(
        "Which privacy laws should the rights section mention?",
        {key: RIGHTS_REGIONS[key] for key in RIGHTS_REGIONS},
        DEFAULTS["rights_regions"],
    )
    answers["retention_notes"] = _ask(
        "Any special retention note to add (optional)", ""
    )
    answers["custom_notes"] = _ask(
        "Anything else the policy should mention (optional)", ""
    )

    answers = normalize_answers(answers)
    validate_answers(answers)
    return answers
