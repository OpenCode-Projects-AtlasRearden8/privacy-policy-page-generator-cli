# Status

## What was built

`privacy-policy-generator` is a Python 3.9+ command-line tool that interviews a
site owner about a small static site or author business and generates:

- `privacy-policy.md` — a plain-English privacy policy in Markdown.
- `privacy-policy.html` — a standalone HTML page with embedded, print-friendly
  CSS and no external resources.
- `verification-checklist.md` — a checklist of concrete things to verify before
  publishing, tailored to the services and data the owner selected.

It can run interactively or from a JSON answers file. Optional `--save-answers`
writes the answers used. The tool uses only the Python standard library at
runtime, never makes network calls, and does not include tracking or analytics.
It includes an explicit "not legal advice" note in the generated policy and the
checklist.

Project contents:

- `privacy_policy_generator/` — answers validation, catalog, interview, policy
  builder, checklist builder, and CLI.
- `tests/` — 38 offline pytest tests, including unit tests, CLI tests, an
  interview test, and three snapshot tests.
- `README.md` — features, usage commands, example JSON, test instructions.
- `LICENSE` — MIT, with the exact line `Copyright (c) 2026 Asdale Dynamics, LLC`.
- `idea.md` — the problem, audience, alternatives, and build decision.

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

## Verification results

- `python3 -m pytest -q` → **38 passed** (offline, no network access).
- `python3 -m compileall -q privacy_policy_generator tests` → completed without
  errors.
- CLI smoke test with `tests/fixtures/sample_answers.json` and `--save-answers`
  wrote all four expected files.
- Interactive smoke test with piped answers completed and wrote the three
  expected files.
- Generated HTML parsed with Python's `html.parser`; it contains no `<script>`
  or `<link>` tags and no external resources.
- Generated output checked for `TODO`, `TBD`, `lorem ipsum`, and `placeholder`;
  none found.
- `LICENSE` line 3 matches the required copyright line exactly.
- `README.md` contains a `## Usage` section with copy-paste commands and credits
  Asdale Dynamics, LLC.

## Known gaps

- The tool does not provide legal advice, does not verify compliance, and does
  not check third-party privacy policies or data processing agreements.
- The service catalog is intentionally small and English-only. Sites using a
  provider not in the catalog will need to add an entry or edit the output.
- The generated policy is a starting point; it must be reviewed against the
  owner's actual setup before publishing.
- No PDF export, automatic publishing, cookie scanning, or site crawling.
- Snapshot tests compare exact wording, so intentional text changes require
  regenerating the snapshot files.
