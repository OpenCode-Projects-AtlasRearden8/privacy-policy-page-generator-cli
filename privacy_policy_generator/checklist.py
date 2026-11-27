"""Build a practical verification checklist from the same answers."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List

from privacy_policy_generator.catalog import SERVICES


@dataclass
class ChecklistGroup:
    title: str
    items: List[str] = field(default_factory=list)


def build_checklist(answers: Dict[str, Any]) -> List[ChecklistGroup]:
    data = set(answers["data_collected"])
    services = set(answers["services"])
    groups: List[ChecklistGroup] = []

    publish = ChecklistGroup(
        "Before you publish",
        [
            "Read the generated policy end to end and delete anything that does not match your site.",
            "Publish the policy at a stable address such as /privacy/ and link it in the footer of every page.",
            "Confirm the effective date is correct and update it whenever the policy changes.",
            f"Send a test message to {answers['contact_email']} and confirm someone monitors it.",
            "Save a copy of the answers used to generate this policy so later edits stay accurate.",
        ],
    )
    if answers["site_url"]:
        publish.items.append(
            f"Open {answers['site_url']} in a private browser window and follow the privacy link from the live page."
        )
    else:
        publish.items.append(
            "Add your real site address to the answers file, regenerate, and check that the published link works."
        )
    groups.append(publish)

    services_group = ChecklistGroup("Check each service")
    for key in answers["services"]:
        service = SERVICES[key]
        services_group.items.append(
            f"Open your {service['label']} settings and confirm the policy's description of {service['purpose']} is still accurate."
        )
    if services_group.items:
        services_group.items.append(
            "Keep each provider's data processing agreement or terms on file where your plan offers one."
        )
        services_group.items.append(
            "Check every provider's privacy policy link is reachable from your site or records."
        )
        groups.append(services_group)

    data_group = ChecklistGroup("Check the data you collect")
    if "server_logs" in data:
        data_group.items.append(
            "Open your host's dashboard and confirm how long access logs are kept; make the retention section match."
        )
    if "newsletter_email" in data or services & {
        "buttondown",
        "mailchimp",
        "convertkit",
        "substack",
        "bookfunnel",
    }:
        data_group.items.append(
            "In your email provider, turn on double opt-in and confirm every email includes a working unsubscribe link."
        )
        data_group.items.append(
            "Find the delete-subscriber control and test it with a test address."
        )
    if "contact_form" in data or services & {"formspree", "google_forms", "netlify"}:
        data_group.items.append(
            "Submit a test message through the contact form and confirm where it is stored and who can read it."
        )
    if "purchases" in data or answers["sells_products"]:
        data_group.items.append(
            "Make a low-value test purchase and confirm the receipt, refund wording, and tax handling match the policy."
        )
        data_group.items.append(
            "Confirm your payment provider shows its own privacy policy at checkout."
        )
    if "comments" in data or "disqus" in services:
        data_group.items.append(
            "Post a test comment, then confirm you can delete it and the commenter's details."
        )
    if "accounts" in data:
        data_group.items.append(
            "Create a test account, then confirm you can export and delete its data."
        )
    if "analytics" in data or services & {"google_analytics", "plausible"}:
        data_group.items.append(
            "Open your analytics dashboard and confirm the retention and anonymisation settings match the policy."
        )
    if "google_analytics" in services:
        data_group.items.append(
            "Decide whether your Google Analytics setup needs a cookie banner, and record the decision."
        )
    if "cookies" in data:
        data_group.items.append(
            "List every cookie your site sets, then confirm the cookies section describes them accurately."
        )
    if "affiliate" in data or "amazon_associates" in services:
        data_group.items.append(
            "Add a short affiliate disclosure next to the links themselves, not only in this policy."
        )
    if "youtube" in services:
        data_group.items.append(
            "Check whether your video embeds use privacy-enhanced mode and update the third-party section if not."
        )
    if not data_group.items:
        data_group.items.append(
            "Use your browser's network panel to confirm the site loads no tracking scripts."
        )
    groups.append(data_group)

    rights_group = ChecklistGroup("Test privacy requests")
    rights_group.items.append(
        "Write down the steps you will follow when someone asks to see or delete their data."
    )
    rights_group.items.append(
        "Send yourself a test request through the contact route and time how long a reply takes."
    )
    if "gdpr" in answers["rights_regions"]:
        rights_group.items.append(
            "Write one sentence for each use of data explaining your legal basis, and keep it in your records."
        )
        rights_group.items.append(
            "Confirm where your providers process data and whether their transfer safeguards are documented."
        )
    if "ccpa" in answers["rights_regions"]:
        rights_group.items.append(
            "Add a 'Do not sell or share my personal information' route only if you actually sell or share data as California law defines it."
        )
    if answers["children"]:
        rights_group.items.append(
            "Document how you obtain and record parental consent before collecting a child's information."
        )
    else:
        rights_group.items.append(
            "Confirm your sign-up forms and newsletter are not written or marketed for children under 13."
        )
    groups.append(rights_group)

    keep = ChecklistGroup(
        "Keep it current",
        [
            "Add a calendar reminder to review this policy every six months or whenever you add a service.",
            "When you change hosts, payment providers, or newsletter tools, regenerate the policy and republish it.",
            "Keep the Markdown source in version control so you can see what changed and when.",
            "Ask a qualified professional to review the policy if you start collecting sensitive data or operate in a regulated field.",
        ],
    )
    groups.append(keep)

    return groups


def render_checklist(answers: Dict[str, Any], groups: List[ChecklistGroup]) -> str:
    lines: List[str] = [
        f"# Verification checklist for {answers['site_name']}",
        "",
        "Use this checklist after you publish the generated privacy policy. "
        "It turns the policy into concrete things you can check in your own "
        "accounts and on your own site. It is not legal advice.",
        "",
    ]
    for group in groups:
        lines.append(f"## {group.title}")
        lines.append("")
        for item in group.items:
            lines.append(f"- [ ] {item}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"
