import json
from pathlib import Path

import pytest

from privacy_policy_generator.answers import normalize_answers

FIXTURE = Path(__file__).parent / "fixtures" / "sample_answers.json"


@pytest.fixture()
def answers():
    return normalize_answers(json.loads(FIXTURE.read_text(encoding="utf-8")))
