# Status

## What was built

`privacy-policy-generator` is a Python 3.9+ command-line tool that interviews a
site owner about a small static site or author business and generates:

- `privacy-policy.md` — a plain-English privacy policy in Markdown.
- `privacy-policy.html` — a standalone HTML page with embedded, print-friendly
  CSS, light/dark mode support, and no external resources.
- `verification-checklist.md` — a checklist of concrete things to verify before
  publishing, tailored to the services and data the owner selected.

It can run interactively or from a JSON answers file. Optional `--save-answers`
writes the answers used. The tool uses only the Python standard library at
runtime, never makes network calls, and does not include tracking or analytics.
It includes an explicit "not legal advice" note in the generated policy and the
checklist.

Key behavior:

- Conditional sections only appear when relevant: cookies, analytics, payments,
  international transfers, children's privacy, and GDPR/CCPA rights.
- Selecting `purchases` or a payment provider adds the payments section even if
  `sells_products` was not set.
- Newsletter policies include an unsubscribe and deletion reminder.
- Children's wording refers to the local legal age as well as 13.
- The HTML output contains no `<script>`, `<link>`, fonts, or images.
- The CLI refuses invalid answers with readable errors and lists allowed keys.

Project contents:

- `privacy_policy_generator/` — answers validation, catalog, interview, policy
  builder, checklist builder, and CLI.
- `tests/` — 54 offline pytest tests, including unit tests, CLI tests, an
  interview test, catalog integrity tests, a full-catalog matrix test, a network
  guard test, and three snapshot tests.
- `README.md` — quick start, audience, output examples, usage commands, answers
  reference, troubleshooting, privacy/offline behavior, development commands.
- `LICENSE` — MIT, with the exact line `Copyright (c) 2026 Asdale Dynamics, LLC`.
- `idea.md` — the problem, audience, alternatives, and build decision.
- `pyproject.toml` — installable package with a `privacy-policy-generator`
  console script.

## How to run it

Interactive:

```bash
python3 -m privacy_policy_generator
```

From a JSON answers file:

```bash
python3 -m privacy_policy_generator --config answers.json --out-dir privacy-output
```

Run the tests:

```bash
python3 -m pytest -q
```

Build the package offline:

```bash
python3 -m build --no-isolation
```

## Verification results

- `python3 -m pytest -q` → **54 passed** (offline, no network access).
- `python3 -m pyflakes privacy_policy_generator tests` → no findings.
- `python3 -m compileall -q privacy_policy_generator tests` → completed without
  errors.
- `python3 -m build --no-isolation` → built
  `privacy_policy_generator-1.0.0.tar.gz` and
  `privacy_policy_generator-1.0.0-py3-none-any.whl` successfully, with no
  packaging warnings after modernizing the license metadata.
- CLI smoke test with `tests/fixtures/sample_answers.json` and `--save-answers`
  wrote all four expected files.
- Interactive smoke test with piped answers completed and wrote the three
  expected files.
- Generated HTML parsed with Python's `html.parser`; it contains no `<script>`,
  `<link>`, or `<img>` tags.
- Generated output checked for `TODO`, `TBD`, `lorem ipsum`, and `placeholder`;
  none found.
- `LICENSE` line 3 matches the required copyright line exactly.
- `README.md` contains a `## Usage` section with copy-paste commands and credits
  Asdale Dynamics, LLC.

## Known gaps

- The tool does not provide legal advice, does not verify compliance, and does
  not check third-party privacy policies or data processing agreements.
- The service catalog is intentionally small and English-only. Sites using a
  provider not in the catalog need a new catalog entry or a manual edit.
- The generated policy is a starting point; it must be reviewed against the
  owner's actual setup before publishing.
- No PDF export, automatic publishing, cookie scanning, or site crawling.
- No automatic validation that `site_url` is reachable; it is treated as text.
- Snapshot tests compare exact wording, so intentional text changes require
  regenerating the snapshot files.
- The interactive interview is tested with a mocked input stream, not a full
  terminal emulator.
