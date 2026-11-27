from privacy_policy_generator.interview import run_interview


def feed(monkeypatch, values):
    queue = list(values)

    def fake_input(prompt=""):
        return queue.pop(0)

    monkeypatch.setattr("builtins.input", fake_input)


def test_interview_collects_answers(monkeypatch):
    feed(
        monkeypatch,
        [
            "Test Site",
            "",
            "Test Owner",
            "1",
            "test@example.test",
            "",
            "2026-01-01",
            "1,2",
            "1",
            "n",
            "n",
            "1",
            "",
            "",
        ],
    )
    answers = run_interview()
    assert answers["site_name"] == "Test Site"
    assert answers["owner_name"] == "Test Owner"
    assert answers["contact_email"] == "test@example.test"
    assert answers["jurisdiction"] == "the United States"
    assert answers["data_collected"] == ["newsletter_email", "contact_form"]
    assert answers["services"] == ["github_pages"]
    assert answers["sells_products"] is False
    assert answers["rights_regions"] == ["gdpr"]
    assert answers["entity_name"] == "Test Owner"


def test_interview_asks_for_business_name(monkeypatch):
    feed(
        monkeypatch,
        [
            "Test Site",
            "",
            "Test Owner",
            "3",
            "Test Business, LLC",
            "test@example.test",
            "Indiana",
            "2026-01-01",
            "3",
            "1",
            "y",
            "1",
            "n",
            "1,2",
            "",
            "",
        ],
    )
    answers = run_interview()
    assert answers["entity_type"] == "llc"
    assert answers["entity_name"] == "Test Business, LLC"
    assert answers["sells_products"] is True
    assert answers["product_types"] == ["ebook"]
