# Privacy Policy Generator

A small, offline Python CLI that interviews you about a static site or author
business and writes a plain-English privacy policy in Markdown and HTML, plus a
verification checklist. Built for solo authors, hobbyist developers, and
micro-businesses who need a policy that matches what their site actually does.

No account. No network. No tracking. No legal advice.

Maintained by **Asdale Dynamics, LLC**.

> **Not legal advice.** This tool helps you describe your site in plain English.
> It does not provide legal advice, does not guarantee compliance with any law,
> and does not replace a qualified professional. Read the generated policy end
> to end and adapt it to your situation.

## Quick start

From this folder:

```bash
python3 -m privacy_policy_generator
```

Answer the questions, pressing Enter to accept each default. The tool writes
three files to `privacy-output/`:

```text
privacy-output/privacy-policy.md
privacy-output/privacy-policy.html
privacy-output/verification-checklist.md
```

Prefer a repeatable run? Put your answers in `answers.json` and run:

```bash
python3 -m privacy_policy_generator --config answers.json --out-dir privacy-output
```

Run the tests:

```bash
python3 -m pytest -q
```

## Who it's for

This is for people who run a small, mostly static site and need a privacy policy
they can actually read:

- **Indie authors** with a book page, a newsletter, a Gumroad or Payhip store,
  or affiliate links.
- **Beginner developers** publishing a portfolio, notes site, or project page on
  GitHub Pages, Netlify, or Cloudflare Pages.
- **Small business owners** who collect contact messages or email addresses and
  want a policy that matches their real tools.
- **Anyone who wants to work offline** without an account, a web form, or an
  upsell.

The writing style is deliberately plain: short sentences, concrete examples, and
no legal jargon unless a section needs it.

## Why this exists

Most free privacy-policy tools are web forms that want an account, upsell a paid
plan, and produce dense legal text that mentions cookies and analytics you may
not use. The result is a document that is both hard to read and inaccurate.

This tool asks about your real setup — newsletter, contact form, host, payment
provider, analytics, affiliate links, children's content — and only writes the
sections that apply. It also gives you a checklist of concrete things to verify
before you publish, such as how long your host keeps logs or whether your email
provider offers a data processing agreement.

## What you get

A Markdown policy you can keep in version control:

```markdown
# Privacy Policy for Maple & Circuit

**Effective date:** 2026-11-27

## Who we are and how to contact us

Maple & Circuit is run by Maple & Circuit, LLC, a limited liability company
based in Indiana, USA.

This page explains, in plain English, what information the site collects, why
it is collected, and the choices you have.
```

A standalone HTML page with embedded CSS, light and dark mode support, and no
external fonts, scripts, or images.

A checklist with practical steps like:

```markdown
## Check the data you collect

- [ ] In your email provider, turn on double opt-in and confirm every email
  includes a working unsubscribe link.
- [ ] Submit a test message through the contact form and confirm where it is
  stored and who can read it.
- [ ] Make a low-value test purchase and confirm the receipt, refund wording,
  and tax handling match the policy.
```

## Features

- Interactive interview with sensible defaults, or a JSON answers file for
  repeatable runs.
- Markdown and standalone HTML output with embedded, print-friendly CSS.
- Conditional sections: cookies, analytics, payments, international transfers,
  children's privacy, and rights for GDPR and CCPA/CPRA readers.
- A separate verification checklist with checkboxes and service-specific steps.
- Honest by design: it does not claim you comply with a law, does not invent
  third-party links, and includes a plain-English "not legal advice" note.
- Fully offline and dependency-free at runtime. Python standard library only.
- Snapshot tests, unit tests, CLI tests, and an offline network guard test.

## Requirements

- Python 3.9 or newer.
- `pytest` only if you want to run the test suite.

The generator itself has no third-party runtime dependencies.

## Usage

Run the interview from the project folder:

```bash
python3 -m privacy_policy_generator
```

Choose a different output folder and keep a copy of your answers:

```bash
python3 -m privacy_policy_generator --out-dir site/privacy --save-answers
```

Run non-interactively from a JSON answers file:

```bash
python3 -m privacy_policy_generator --config answers.json --out-dir privacy-output
```

Print the Markdown to the terminal as well as writing the files:

```bash
python3 -m privacy_policy_generator --config answers.json --print
```

Install the `privacy-policy-generator` command if you prefer:

```bash
python3 -m pip install .
privacy-policy-generator --config answers.json --out-dir privacy-output
```

Show help or version:

```bash
python3 -m privacy_policy_generator --help
python3 -m privacy_policy_generator --version
```

If you are offline and `pip install .` tries to fetch build tools, skip the
install and use the `python3 -m privacy_policy_generator` commands above. They
need nothing beyond the standard library.

## Example answers file

Copy this into `answers.json`, change the values to match your site, and run the
command above. The example is a fictional author business.

```json
{
  "site_name": "Maple & Circuit",
  "site_url": "https://mapleandcircuit.com",
  "owner_name": "Jordan Maple",
  "entity_type": "llc",
  "entity_name": "Maple & Circuit, LLC",
  "contact_email": "privacy@mapleandcircuit.com",
  "jurisdiction": "Indiana, USA",
  "effective_date": "2026-11-27",
  "data_collected": [
    "newsletter_email",
    "contact_form",
    "server_logs",
    "analytics",
    "purchases",
    "affiliate"
  ],
  "services": [
    "github_pages",
    "buttondown",
    "gumroad",
    "plausible",
    "amazon_associates"
  ],
  "sells_products": true,
  "product_types": ["ebook", "template"],
  "children": false,
  "retention_notes": "Newsletter records are deleted within 30 days of an unsubscribe request.",
  "rights_regions": ["gdpr", "ccpa"],
  "custom_notes": "If you buy through an affiliate link, the seller may pay us a small commission at no extra cost to you."
}
```

Valid keys for the list fields are defined in
`privacy_policy_generator/catalog.py`. The validator prints the allowed values
when it finds a typo.

| Field | Meaning |
| --- | --- |
| `site_name` | Public name of the site or author business. |
| `site_url` | Public address, or an empty string. |
| `owner_name` | Person responsible for the site. |
| `entity_type` | `individual`, `sole_proprietor`, `llc`, `corporation`, `partnership`, or `nonprofit`. |
| `entity_name` | Registered business name. Defaults to `owner_name`. |
| `contact_email` | Where readers send privacy questions. |
| `jurisdiction` | Where the business is based. |
| `effective_date` | `YYYY-MM-DD`. Defaults to today. |
| `data_collected` | Any of `newsletter_email`, `contact_form`, `server_logs`, `analytics`, `cookies`, `purchases`, `comments`, `accounts`, `surveys`, `affiliate`. Selecting `purchases` adds the payments section. |
| `services` | Any of `github_pages`, `netlify`, `cloudflare_pages`, `buttondown`, `mailchimp`, `convertkit`, `substack`, `gumroad`, `stripe`, `payhip`, `lemon_squeezy`, `google_analytics`, `plausible`, `formspree`, `google_forms`, `disqus`, `bookfunnel`, `amazon_associates`, `youtube`. Payment providers add the payments section. |
| `sells_products` | `true` or `false`. |
| `product_types` | Any of `ebook`, `paperback`, `course`, `template`, `consulting`, `physical`. Required when `sells_products` is true. |
| `children` | `true` if the site is specifically made for children under 13. |
| `retention_notes` | Optional sentence about retention. |
| `rights_regions` | Any of `gdpr`, `ccpa`, `other_us`, `other`. |
| `custom_notes` | Optional extra paragraph. |

## How the generated policy is organized

The policy always starts with who runs the site and how to make contact. It then
covers only the parts that match your answers:

1. What the policy covers.
2. What information is collected and how it is used.
3. Cookies and analytics, including an honest "none" statement when you do not
   use them.
4. Third-party services, described by purpose rather than invented links.
5. Payments, when you sell something or select a payment provider.
6. Children's privacy.
7. Retention periods.
8. Privacy rights for the regions you select.
9. International transfers when GDPR applies.
10. Security, changes, contact details, and the plain-English disclaimer.

The checklist is separate on purpose. The policy tells readers what you do; the
checklist tells you what to verify in your hosting, email, payment, and analytics
accounts.

## Privacy and offline behavior

- The generator makes no network requests.
- It has no account system, telemetry, analytics, or cookies.
- It reads only the answers file you give it and writes only to the output
  folder you choose.
- The generated HTML contains no external scripts, stylesheets, fonts, or
  images.
- The output may describe third-party services you selected. Those services have
  their own privacy practices, and the checklist reminds you to review them.

The test suite includes a network guard test that fails if the CLI opens a
socket.

## Troubleshooting

**"data_collected contains unknown values"** — use one of the keys in the table
above. The error message lists the allowed values.

**"contact_email must look like an email address"** — use a real address with an
`@` and a domain, such as `privacy@example.com`.

**"product_types cannot be empty when sells_products is true"** — add at least
one product type, or set `sells_products` to `false`.

**The output does not mention my host or newsletter tool** — add it to
`services` in the answers file and regenerate. If it is not in the catalog yet,
add an entry to `privacy_policy_generator/catalog.py`.

**I want different wording** — edit the generated Markdown and HTML directly, or
change the templates in `privacy_policy_generator/policy.py`. If you change the
templates, refresh the snapshot files described below.

## Run the tests

```bash
python3 -m pytest -q
```

The snapshot tests compare generated output against the files in
`tests/snapshots/`. If you intentionally change the wording, regenerate the
snapshots by running the generator on `tests/fixtures/sample_answers.json` and
updating those three files.

## Development

```text
privacy_policy_generator/
  answers.py      answer normalisation and validation
  catalog.py      data types, services, products, and rights regions
  checklist.py    verification checklist builder
  cli.py          command-line interface
  interview.py    interactive questions
  policy.py       policy content and Markdown/HTML renderers
tests/
  fixtures/       sample answers
  snapshots/      expected Markdown, HTML, and checklist output
```

Install the optional development tools:

```bash
python3 -m pip install -e ".[dev]"
```

Useful commands:

```bash
python3 -m pytest -q
python3 -m pyflakes privacy_policy_generator tests
python3 -m compileall -q privacy_policy_generator tests
```

## What this tool does not do

- It does not provide legal advice or guarantee compliance with any law.
- It does not fetch or check third-party privacy policies.
- It does not scan your site, set cookies, or send analytics.
- It does not publish anything for you.
- It does not replace a lawyer, a data protection officer, or your own review.

Read the generated policy end to end, work through the checklist, and consult a
qualified professional if your situation is complex or regulated.

## License

MIT. See [LICENSE](LICENSE).

Copyright (c) 2026 Asdale Dynamics, LLC.

Built and maintained by [Asdale Dynamics, LLC](https://dylanasdale.github.io),
which publishes beginner-friendly AI education, books, and practical local-first
tools.
