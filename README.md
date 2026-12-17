# XPA Sales Validation (Make.com)

Make.com scenario that checks a sales rep's closed deals against the CRM and the order system before commission is paid. For a sale on the rep's sales tracker it:

1. Pulls the **call** and the **lead** from Close CRM.
2. Finds the customer's **order in Printavo** and checks two things:
   - **Artwork:** has the "✔️Artwork Approved" message gone out? → *Artwork Sent* column.
   - **Payment:** is anything still outstanding? → *Invoice Paid* column (`Paid` or `Didnt Pay (<amount>)`).
3. Writes both results back to the sale's row on the Google Sheets sales tracker.

A third check, an **AI call-quality scorecard** on the Close call transcript for the *Call Validation* column, is built but not connected yet (`prompts/call-qa-scorecard.md`).

```
blueprint/xpa-sales-validation.blueprint.json   the scenario, ready to import (IDs and names replaced with placeholders)
prompts/call-qa-scorecard.md                    AI agent prompt for grading the sales call (not connected yet)
docs/flow.md                                    flow diagram, what each branch writes, sheet columns
docs/known-issues.md                            bugs and gaps found in the current version
examples/printavo-order-excerpt.json            the Printavo fields the checks rely on
scripts/sanitize.py                             clean a fresh export before committing
scripts/describe.py                             print the module tree of a blueprint
```

## Stack

Make.com (Routers, Aggregators, Make AI Agents) · Close CRM (app + API calls) · Printavo · Google Sheets

## Import into Make

1. **Create a new scenario → ⋯ → Import Blueprint** → `blueprint/xpa-sales-validation.blueprint.json`.
2. Re-select the connections: Google Sheets, Close CRM (use one account for [12], [13] and [21]), Printavo, and the Make AI connection if you wire in the QA agent.
3. Replace the placeholders:
   - `YOUR_SPREADSHEET_ID` in the Sheets modules
   - `your test client name` in [2]
   - `YOUR_TEST_CALL_ID` in [12]

   Better still, map these from the row being checked (see known issue 1).
4. Run once and check columns O and P on that row.

## Updating the repo after changing the scenario

```bash
cp scripts/sanitize.local.example.json scripts/sanitize.local.json   # once: add the real values (git-ignored)
# Make: ⋯ → Export Blueprint → save as raw/xpa.raw.json (git-ignored)
python3 scripts/sanitize.py raw/xpa.raw.json
git diff blueprint/
git commit -am "XPA Sales Validation: <what changed>"
```

## Known issues

See `docs/known-issues.md`. The main ones:
- **It's still a test build.** The client name and the Close call ID are hard-coded, so it checks one sale.
- **Unpaid orders can show as "Paid".** The artwork branches write `Paid` before payment is checked, and payment is only checked once artwork is approved.
- **Call validation isn't connected.** The transcript is fetched, but the QA agent isn't wired in yet.
