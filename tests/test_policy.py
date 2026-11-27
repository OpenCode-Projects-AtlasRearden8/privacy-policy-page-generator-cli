from privacy_policy_generator.policy import (
    build_policy,
    render_html,
    render_markdown,
)


def section_titles(policy):
    return [section.title for section in policy.sections]


def test_full_policy_has_expected_sections(answers):
    policy = build_policy(answers)
    titles = section_titles(policy)
    assert titles[0] == "Who we are and how to contact us"
    assert "Information we collect" in titles
    assert "Cookies and analytics" in titles
    assert "Third-party services" in titles
    assert "Payments and purchases" in titles
    assert "Your privacy rights" in titles
    assert "International transfers" in titles
    assert "Contact" in titles
    assert "About this policy" in titles


def test_minimal_policy_omits_payments_and_transfers(answers):
    answers.update(
        {
            "sells_products": False,
            "product_types": [],
            "rights_regions": [],
            "data_collected": ["server_logs"],
            "services": ["github_pages"],
            "custom_notes": "",
        }
    )
    policy = build_policy(answers)
    titles = section_titles(policy)
    assert "Payments and purchases" not in titles
    assert "International transfers" not in titles
    assert "Additional details" not in titles


def test_markdown_starts_with_title_and_date(answers):
    markdown = render_markdown(build_policy(answers))
    assert markdown.startswith("# Privacy Policy for Maple & Circuit\n")
    assert "**Effective date:** 2026-11-27" in markdown
    assert "## Third-party services" in markdown
    assert "Gumroad for digital product sales." in markdown
    assert "Maple & Circuit, LLC" in markdown


def test_markdown_mentions_selected_data_and_omits_unselected(answers):
    markdown = render_markdown(build_policy(answers))
    assert "Newsletter sign-up" in markdown
    assert "Purchases" in markdown
    assert "User accounts" not in markdown
    assert "Comments" not in markdown


def test_cookies_section_is_honest_when_no_analytics(answers):
    answers.update(
        {
            "data_collected": ["server_logs"],
            "services": ["github_pages"],
        }
    )
    markdown = render_markdown(build_policy(answers))
    assert "does not use advertising cookies" in markdown
    assert "Plausible Analytics" not in markdown


def test_google_analytics_adds_cookie_warning(answers):
    answers.update(
        {
            "data_collected": ["server_logs", "analytics"],
            "services": ["github_pages", "google_analytics"],
        }
    )
    markdown = render_markdown(build_policy(answers))
    assert "Google Analytics" in markdown
    assert "cookie banner" not in markdown.lower()


def test_children_section_changes_with_answer(answers):
    answers["children"] = True
    markdown = render_markdown(build_policy(answers))
    assert "intended for children" in markdown
    assert "parent or guardian" in markdown


def test_html_is_standalone_and_escapes_content(answers):
    answers["custom_notes"] = 'Contact <script>alert("x")</script> & team.'
    page = render_html(build_policy(answers))
    assert page.startswith("<!DOCTYPE html>")
    assert "<title>Privacy Policy for Maple &amp; Circuit</title>" in page
    assert "<script>alert" not in page
    assert "&lt;script&gt;alert" in page
    assert "&amp; team" in page


def test_html_has_no_external_resources(answers):
    page = render_html(build_policy(answers))
    assert "<link" not in page
    assert "<script" not in page
    assert "@import" not in page
    assert 'src="' not in page


def test_output_has_no_placeholder_language(answers):
    policy = build_policy(answers)
    text = (render_markdown(policy) + render_html(policy)).lower()
    for word in ("todo", "tbd", "lorem ipsum", "insert ", "placeholder"):
        assert word not in text


def test_operator_sentence_for_individual():
    from privacy_policy_generator.answers import normalize_answers

    answers = normalize_answers(
        {
            "site_name": "Small Notes",
            "owner_name": "Sam Reed",
            "contact_email": "sam@smallnotes.test",
            "entity_type": "individual",
        }
    )
    markdown = render_markdown(build_policy(answers))
    assert "Small Notes is run by Sam Reed." in markdown
