# Privacy Policy Generator

A small, offline Python CLI that interviews you about a static site or author
business and writes a plain-English privacy policy in Markdown and HTML, plus a
verification checklist. Built for solo authors, hobbyist developers, and
micro-businesses who need a policy that matches what their site actually does.

No account. No network. No tracking. No legal advice.

Maintained by **Asdale Dynamics, LLC**.

## Why this exists

Most free privacy-policy tools are web forms that want an account, upsell a paid
plan, and produce dense legal text that mentions cookies and analytics you may
not use. The result is a document that is both hard to read and inaccurate.

This tool asks about your real setup — newsletter, contact form, host, payment
provider, analytics, affiliate links, children's content — and only writes the
sections that apply. It also gives you a checklist of concrete things to verify
before you publish, such as how long your host keeps logs or whether your email
provider offers a data processing agreement.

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
- Snapshot tests and unit tests.

## Requirements

- Python 3.9 or newer.
- `pytest` only if you want to run the test suite.

## Usage

Run the interview from the project folder:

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
| `data_collected` | Any of `newsletter_email`, `contact_form`, `server_logs`, `analytics`, `cookies`, `purchases`, `comments`, `accounts`, `surveys`, `affiliate`. |
| `services` | Any of `github_pages`, `netlify`, `cloudflare_pages`, `buttondown`, `mailchimp`, `convertkit`, `substack`, `gumroad`, `stripe`, `payhip`, `lemon_squeezy`, `google_analytics`, `plausible`, `formspree`, `google_forms`, `disqus`, `bookfunnel`, `amazon_associates`, `youtube`. |
| `sells_products` | `true` or `false`. |
| `product_types` | Any of `ebook`, `paperback`, `course`, `template`, `consulting`, `physical`. Required when `sells_products` is true. |
| `children` | `true` if the site is specifically made for children under 13. |
| `retention_notes` | Optional sentence about retention. |
| `rights_regions` | Any of `gdpr`, `ccpa`, `other_us`, `other`. |
| `custom_notes` | Optional extra paragraph. |

## Run the tests

```bash
python3 -m pytest -q
```

The snapshot tests compare generated output against the files in
`tests/snapshots/`. If you intentionally change the wording, regenerate the
snapshots by running the generator on `tests/fixtures/sample_answers.json` and
updating those three files.

## What this tool does not do

- It does not provide legal advice or guarantee compliance with any law.
- It does not fetch or check third-party privacy policies.
- It does not scan your site, set cookies, or send analytics.
- It does not publish anything for you.

Read the generated policy end to end, work through the checklist, and consult a
qualified professional if your situation is complex or regulated.

## Project layout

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

## License

MIT. See [LICENSE](LICENSE).

Copyright (c) 2026 Asdale Dynamics, LLC.

Built and maintained by [Asdale Dynamics, LLC](https://dylanasdale.github.io).
