"""Build the policy content and render it as Markdown or HTML."""

from __future__ import annotations

import html
from dataclasses import dataclass, field
from typing import Any, Dict, List, Tuple

from privacy_policy_generator.answers import ENTITY_TYPES
from privacy_policy_generator.catalog import (
    DATA_TYPES,
    PAYMENT_SERVICES,
    PRODUCT_TYPES,
    RIGHTS_REGIONS,
    SERVICES,
)

Block = Tuple[str, Any]


@dataclass
class Section:
    title: str
    blocks: List[Block] = field(default_factory=list)


@dataclass
class Policy:
    title: str
    effective_date: str
    site_name: str
    sections: List[Section] = field(default_factory=list)


def _p(text: str) -> Block:
    return ("p", text)


def _ul(items: List[str]) -> Block:
    return ("ul", items)


def _h3(text: str) -> Block:
    return ("h3", text)


def _join(items: List[str]) -> str:
    if not items:
        return ""
    if len(items) == 1:
        return items[0]
    if len(items) == 2:
        return f"{items[0]} and {items[1]}"
    return ", ".join(items[:-1]) + f", and {items[-1]}"


def _operator(answers: Dict[str, Any]) -> str:
    entity_type = answers["entity_type"]
    if entity_type == "individual":
        return answers["owner_name"]
    if entity_type == "sole_proprietor":
        return f"{answers['owner_name']}, doing business as {answers['entity_name']}"
    return answers["entity_name"]


def _operator_sentence(answers: Dict[str, Any]) -> str:
    operator = _operator(answers)
    entity_type = answers["entity_type"]
    if entity_type == "individual":
        return f"{answers['site_name']} is run by {operator}."
    article = ENTITY_TYPES[entity_type]
    return (
        f"{answers['site_name']} is run by {operator}, "
        f"{article} based in {answers['jurisdiction']}."
    )


def _section_who(answers: Dict[str, Any]) -> Section:
    blocks: List[Block] = [
        _p(_operator_sentence(answers)),
        _p(
            "This page explains, in plain English, what information the site "
            "collects, why it is collected, and the choices you have. It is "
            "written to match the way this site actually works."
        ),
    ]
    if answers["site_url"]:
        blocks.append(_p(f"The site is published at {answers['site_url']}."))
    blocks.append(
        _p(
            f"You can reach us about anything in this policy at "
            f"{answers['contact_email']}."
        )
    )
    return Section("Who we are and how to contact us", blocks)


def _section_covers(answers: Dict[str, Any]) -> Section:
    blocks = [
        _p(
            f"This policy covers {answers['site_name']} and the pages, "
            "newsletter, and services offered directly on it."
        ),
        _p(
            "It does not cover other websites or services you reach through a "
            "link. Those sites have their own privacy policies, and you should "
            "read them before sharing information there."
        ),
    ]
    return Section("What this policy covers", blocks)


def _section_collect(answers: Dict[str, Any]) -> Section:
    selected = [DATA_TYPES[key] for key in answers["data_collected"]]
    if not selected:
        blocks: List[Block] = [
            _p(
                "This site does not ask you to create an account, submit a form, "
                "or share personal information directly."
            )
        ]
    else:
        blocks = [_p("Depending on how you use the site, we may collect:")]
        blocks.append(_ul([f"{item['label']}: {item['collect']}." for item in selected]))
        blocks.append(
            _p(
                "We only ask for information we need for the purposes described "
                "below. You can choose not to provide optional information, "
                "although some features may not work without it."
            )
        )
    return Section("Information we collect", blocks)


def _section_use(answers: Dict[str, Any]) -> Section:
    selected = [DATA_TYPES[key] for key in answers["data_collected"]]
    uses: List[str] = []
    seen = set()
    for item in selected:
        if item["use"] not in seen:
            seen.add(item["use"])
            uses.append(item["use"])
    blocks: List[Block] = []
    if uses:
        blocks.append(_p("We use the information described above to:"))
        blocks.append(_ul([f"{use[0].upper()}{use[1:]}." for use in uses]))
    else:
        blocks.append(
            _p(
                "Because the site does not collect personal information, there "
                "is no personal information to use or share."
            )
        )
    if "newsletter_email" in answers["data_collected"]:
        blocks.append(
            _p(
                "Every newsletter email includes an unsubscribe link, and you "
                "can ask us to delete your subscriber record at any time."
            )
        )
    blocks.append(
        _p(
            "We do not use your information for unrelated purposes without "
            "telling you first."
        )
    )
    return Section("How we use information", blocks)


def _section_cookies(answers: Dict[str, Any]) -> Section:
    data = set(answers["data_collected"])
    services = set(answers["services"])
    has_google_analytics = "google_analytics" in services
    has_plausible = "plausible" in services
    uses_cookies = "cookies" in data or has_google_analytics or "youtube" in services
    uses_analytics = "analytics" in data or has_google_analytics or has_plausible

    blocks: List[Block] = []
    if uses_cookies:
        blocks.append(
            _p(
                "Cookies are small text files that a site stores in your "
                "browser. Some cookies are needed for the site to work; others "
                "help measure how the site is used."
            )
        )
        blocks.append(
            _p(
                "You can block or delete cookies in your browser settings. "
                "Blocking essential cookies may stop some parts of the site "
                "from working."
            )
        )
    elif uses_analytics:
        blocks.append(
            _p(
                "This site does not use advertising cookies. It does use the "
                "analytics service described below, which reports aggregated "
                "usage rather than tracking individual readers."
            )
        )
    else:
        blocks.append(
            _p(
                "This site does not use advertising cookies, and it does not "
                "load analytics scripts. Your browser may still store basic "
                "files needed to display pages or remember a setting you "
                "choose."
            )
        )

    if has_google_analytics:
        blocks.append(
            _p(
                "This site uses Google Analytics. Google Analytics may set "
                "cookies and collect usage information such as pages viewed "
                "and approximate location. You can learn more in Google's "
                "privacy policy and use Google's opt-out tools if you prefer "
                "not to be measured."
            )
        )
    elif has_plausible:
        blocks.append(
            _p(
                "This site uses Plausible Analytics, which reports aggregated "
                "usage without using cookies or building individual profiles."
            )
        )
    elif uses_analytics:
        blocks.append(
            _p(
                "This site uses analytics that reports aggregated page views. "
                "We use the reports to understand which pages are useful, not "
                "to identify individual readers."
            )
        )

    if uses_analytics and not uses_cookies:
        blocks.append(
            _p(
                "Because this analytics service does not use cookies, there is no "
                "cookie banner to accept for it. If we add advertising or "
                "tracking cookies later, we will update this policy and ask "
                "for your consent where required."
            )
        )
    elif not uses_analytics and not uses_cookies:
        blocks.append(
            _p(
                "If this changes, we will update this policy and, where "
                "required, ask for your consent before setting optional "
                "cookies."
            )
        )

    return Section("Cookies and analytics", blocks)


def _section_third_parties(answers: Dict[str, Any]) -> Section:
    services = [SERVICES[key] for key in answers["services"]]
    blocks: List[Block] = []
    if not services:
        blocks.append(
            _p(
                "This site does not rely on outside services to run. If that "
                "changes, this policy will be updated."
            )
        )
        return Section("Third-party services", blocks)

    blocks.append(
        _p(
            "The site uses a small number of outside services. Each one "
            "processes only the information needed for its job:"
        )
    )
    blocks.append(
        _ul(
            [
                f"{item['label']} for {item['purpose']}. {item['note']}"
                for item in services
            ]
        )
    )
    blocks.append(
        _p(
            "These providers handle information under their own privacy "
            "policies. We choose providers that are appropriate for a small "
            "site, but we cannot control how they operate internally. Please "
            "read their policies if you want the full details."
        )
    )
    return Section("Third-party services", blocks)


def _section_payments(answers: Dict[str, Any]) -> Section:
    products = [PRODUCT_TYPES[key] for key in answers["product_types"]]
    if products:
        opening = f"The site sells {_join(products)}."
    else:
        opening = "The site takes payments for products or services."
    blocks = [
        _p(
            f"{opening} When you buy something, the payment provider handles "
            "your card details. We receive the order information we need to "
            "deliver the product and provide support, such as your name, "
            "email address, and what you bought."
        ),
        _p(
            "We keep order records for as long as tax and accounting rules "
            "require. We do not store your full payment card number."
        ),
    ]
    return Section("Payments and purchases", blocks)


def _section_children(answers: Dict[str, Any]) -> Section:
    if answers["children"]:
        blocks = [
            _p(
                "This site is intended for children, and we take extra care "
                "with their information. We ask for the minimum needed to "
                "provide the activity, and we ask a parent or guardian to "
                "consent where the law requires it."
            ),
            _p(
                "A parent or guardian can contact us at "
                f"{answers['contact_email']} to review, correct, or delete a "
                "child's information."
            ),
        ]
    else:
        blocks = [
            _p(
                "This site is written for adults and is not directed to "
                "children under 13 (or the age set by local law). We do not "
                "knowingly collect personal information from children below "
                "that age."
            ),
            _p(
                "If you believe a child has sent us personal information, "
                f"contact us at {answers['contact_email']} and we will delete "
                "it."
            ),
        ]
    return Section("Children's privacy", blocks)


def _section_retention(answers: Dict[str, Any]) -> Section:
    selected = [DATA_TYPES[key] for key in answers["data_collected"]]
    blocks: List[Block] = []
    if selected:
        blocks.append(
            _p(
                "We keep information only for as long as we need it for the "
                "purpose it was collected:"
            )
        )
        blocks.append(
            _ul(
                [
                    f"{item['label']}: {item['retention']}."
                    for item in selected
                ]
            )
        )
    else:
        blocks.append(
            _p(
                "The site does not keep personal information because it does "
                "not collect any."
            )
        )
    if answers["retention_notes"]:
        blocks.append(_p(answers["retention_notes"]))
    return Section("How long we keep information", blocks)


def _section_rights(answers: Dict[str, Any]) -> Section:
    regions = [RIGHTS_REGIONS[key] for key in answers["rights_regions"]]
    blocks: List[Block] = []
    if regions:
        blocks.append(
            _p(
                "This section describes rights that may apply to readers in: "
                + "; ".join(regions)
                + "."
            )
        )
        blocks.append(_p("If these laws apply to you, you may have the right to:"))
        rights = [
            "ask what personal information we hold about you and receive a copy.",
            "ask us to correct information that is wrong or incomplete.",
            "ask us to delete information we no longer need.",
            "object to or restrict some uses of your information.",
            "ask for your information in a portable format.",
            "withdraw consent where we relied on consent.",
        ]
        if "ccpa" in answers["rights_regions"]:
            rights.append(
                "ask us not to sell or share your personal information, where "
                "that right applies."
            )
        blocks.append(_ul(rights))
        blocks.append(
            _p(
                "To make a request, email "
                f"{answers['contact_email']}. We may ask for enough "
                "information to confirm who you are before we act. We will "
                "respond within the time required by the law that applies to "
                "you."
            )
        )
        blocks.append(
            _p(
                "You also have the right to complain to your local privacy "
                "regulator. We would appreciate the chance to fix the problem "
                "first."
            )
        )
    else:
        blocks.append(
            _p(
                "You can contact us at "
                f"{answers['contact_email']} to ask what information we hold, "
                "to correct it, or to ask us to delete it. We will do our best "
                "to help."
            )
        )
    return Section("Your privacy rights", blocks)


def _section_transfers(answers: Dict[str, Any]) -> Section:
    return Section(
        "International transfers",
        [
            _p(
                "Some of the services described in this policy may process "
                "information in countries other than the one you live in. "
                "Where that happens, we rely on the safeguards offered by "
                "those providers and on the requirements of applicable law."
            )
        ],
    )


def _section_security(answers: Dict[str, Any]) -> Section:
    return Section(
        "How we protect information",
        [
            _p(
                "We use reasonable technical and organisational measures to "
                "protect the information described in this policy. These "
                "include keeping accounts and software up to date, limiting "
                "who can access subscriber and order records, and choosing "
                "established service providers."
            ),
            _p(
                "No website or email system is perfectly secure. If a breach "
                "affects your information, we will notify you and the "
                "authorities when the law requires it."
            ),
        ],
    )


def _section_changes(answers: Dict[str, Any]) -> Section:
    return Section(
        "Changes to this policy",
        [
            _p(
                "We may update this policy when the site or the services it "
                "uses change. The effective date at the top will always show "
                "the latest version."
            ),
            _p(
                "If a change materially affects how we handle your "
                "information, we will post a clear notice on the site or send "
                "an email to subscribers before the change takes effect."
            ),
        ],
    )


def _section_contact(answers: Dict[str, Any]) -> Section:
    return Section(
        "Contact",
        [
            _p(
                f"If you have a question about this policy or your "
                f"information, email {answers['contact_email']}."
            ),
            _p(
                f"{_operator(answers)} is responsible for the site and for "
                f"this policy. The business is based in "
                f"{answers['jurisdiction']}."
            ),
        ],
    )


def _section_disclaimer(answers: Dict[str, Any]) -> Section:
    return Section(
        "About this policy",
        [
            _p(
                "This policy was generated from answers about how the site "
                "works. It is a plain-English description of current "
                "practice, not legal advice. Privacy rules differ by place "
                "and by situation. If you need legal advice, please speak with "
                "a qualified professional."
            )
        ],
    )


def _section_custom(answers: Dict[str, Any]) -> Section:
    return Section("Additional details", [_p(answers["custom_notes"])])


def build_policy(answers: Dict[str, Any]) -> Policy:
    """Turn validated answers into an ordered set of policy sections."""
    sections = [
        _section_who(answers),
        _section_covers(answers),
        _section_collect(answers),
        _section_use(answers),
        _section_cookies(answers),
        _section_third_parties(answers),
    ]
    payment_services = set(answers["services"]) & PAYMENT_SERVICES
    if (
        answers["sells_products"]
        or "purchases" in answers["data_collected"]
        or payment_services
    ):
        sections.append(_section_payments(answers))
    sections.append(_section_children(answers))
    sections.append(_section_retention(answers))
    sections.append(_section_rights(answers))
    if "gdpr" in answers["rights_regions"]:
        sections.append(_section_transfers(answers))
    sections.append(_section_security(answers))
    sections.append(_section_changes(answers))
    sections.append(_section_contact(answers))
    if answers["custom_notes"]:
        sections.append(_section_custom(answers))
    sections.append(_section_disclaimer(answers))
    return Policy(
        title=f"Privacy Policy for {answers['site_name']}",
        effective_date=answers["effective_date"],
        site_name=answers["site_name"],
        sections=sections,
    )


def render_markdown(policy: Policy) -> str:
    lines: List[str] = [f"# {policy.title}", ""]
    lines.append(f"**Effective date:** {policy.effective_date}")
    lines.append("")
    for section in policy.sections:
        lines.append(f"## {section.title}")
        lines.append("")
        for kind, value in section.blocks:
            if kind == "p":
                lines.append(value)
                lines.append("")
            elif kind == "h3":
                lines.append(f"### {value}")
                lines.append("")
            elif kind == "ul":
                for item in value:
                    lines.append(f"- {item}")
                lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_html(policy: Policy) -> str:
    escaped_title = html.escape(policy.title)
    body: List[str] = []
    for section in policy.sections:
        body.append("      <section>")
        body.append(f"        <h2>{html.escape(section.title)}</h2>")
        for kind, value in section.blocks:
            if kind == "p":
                body.append(f"        <p>{html.escape(value)}</p>")
            elif kind == "h3":
                body.append(f"        <h3>{html.escape(value)}</h3>")
            elif kind == "ul":
                body.append("        <ul>")
                for item in value:
                    body.append(f"          <li>{html.escape(item)}</li>")
                body.append("        </ul>")
        body.append("      </section>")
    body_text = "\n".join(body)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escaped_title}</title>
  <style>
    :root {{
      color-scheme: light dark;
      --ink: #1f2933;
      --muted: #52606d;
      --paper: #ffffff;
      --accent: #0b6e4f;
      --rule: #d9e2ec;
    }}
    @media (prefers-color-scheme: dark) {{
      :root {{
        --ink: #e4e7eb;
        --muted: #bcccdc;
        --paper: #111827;
        --accent: #5eead4;
        --rule: #334e68;
      }}
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      background: var(--paper);
      color: var(--ink);
      font: 1rem/1.7 Georgia, "Times New Roman", serif;
    }}
    main {{
      max-width: 46rem;
      margin: 0 auto;
      padding: 3rem 1.25rem 4rem;
    }}
    header {{
      border-bottom: 2px solid var(--accent);
      margin-bottom: 2rem;
      padding-bottom: 1rem;
    }}
    h1 {{
      font-size: clamp(1.8rem, 4vw, 2.6rem);
      line-height: 1.2;
      margin: 0 0 0.5rem;
    }}
    .meta {{
      color: var(--muted);
      font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
      font-size: 0.95rem;
      margin: 0;
    }}
    h2 {{
      font-size: 1.35rem;
      line-height: 1.3;
      margin: 2.25rem 0 0.75rem;
      color: var(--accent);
    }}
    h3 {{ font-size: 1.1rem; margin: 1.5rem 0 0.5rem; }}
    p {{ margin: 0 0 1rem; }}
    ul {{ margin: 0 0 1rem; padding-left: 1.4rem; }}
    li {{ margin-bottom: 0.4rem; }}
    section {{ border-bottom: 1px solid var(--rule); padding-bottom: 0.5rem; }}
    section:last-of-type {{ border-bottom: 0; }}
    footer {{
      color: var(--muted);
      font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
      font-size: 0.85rem;
      margin-top: 2rem;
      text-align: center;
    }}
    a {{ color: var(--accent); }}
    @media print {{
      main {{ max-width: none; padding: 0; }}
      body {{ color: #000; background: #fff; }}
      h2 {{ color: #000; }}
    }}
  </style>
</head>
<body>
  <main>
    <header>
      <h1>{escaped_title}</h1>
      <p class="meta">Effective date: {html.escape(policy.effective_date)}</p>
    </header>
{body_text}
    <footer>
      <p>Generated with privacy-policy-generator by Asdale Dynamics, LLC.</p>
    </footer>
  </main>
</body>
</html>
"""
