from privacy_policy_generator.checklist import build_checklist, render_checklist


def all_items(groups):
    return [item for group in groups for item in group.items]


def test_checklist_has_groups_and_checkboxes(answers):
    groups = build_checklist(answers)
    titles = [group.title for group in groups]
    assert "Before you publish" in titles
    assert "Check each service" in titles
    assert "Check the data you collect" in titles
    assert "Test privacy requests" in titles
    assert "Keep it current" in titles
    text = render_checklist(answers, groups)
    assert text.startswith("# Verification checklist for Maple & Circuit")
    assert text.count("- [ ] ") >= 15


def test_checklist_mentions_selected_services(answers):
    items = " ".join(all_items(build_checklist(answers)))
    assert "Buttondown" in items
    assert "Gumroad" in items
    assert "Plausible" in items
    assert "GitHub Pages" in items
    assert "Amazon Associates" in items


def test_checklist_skips_unselected_services(answers):
    answers.update(
        {
            "services": ["github_pages"],
            "data_collected": ["server_logs"],
            "sells_products": False,
            "product_types": [],
            "rights_regions": [],
            "children": False,
        }
    )
    items = " ".join(all_items(build_checklist(answers)))
    assert "Buttondown" not in items
    assert "Gumroad" not in items
    assert "Google Analytics" not in items
    assert "access logs" in items


def test_checklist_adds_children_guidance(answers):
    answers["children"] = True
    items = " ".join(all_items(build_checklist(answers)))
    assert "parental consent" in items


def test_checklist_notes_legal_basis_for_gdpr(answers):
    items = " ".join(all_items(build_checklist(answers)))
    assert "legal basis" in items


def test_checklist_mentions_site_url(answers):
    items = " ".join(all_items(build_checklist(answers)))
    assert "https://mapleandcircuit.com" in items
