# How the scenario runs

```mermaid
flowchart TD
  S["[2] Sheets: search rows<br/>sales tracker · July-Sep · col A = client"] --> C["[12] Close: get call"]
  C --> T["[13] Close API: call transcript + summary"]
  T --> L["[21] Close: get lead"]
  L --> PS["[22] Printavo: search orders<br/>by lead contact name"]
  PS --> AG["[28] Aggregate order IDs<br/>customer name = contact name"]
  AG --> PG["[25] Printavo: get order<br/>first match"]
  PG --> AG2["[43] Aggregate messages +<br/>amount outstanding"]
  AG2 --> R{"[54] Router"}
  R -- "Artwork Check" --> RA{"[48]"}
  RA -- "subject contains ✔️Artwork Approved" --> U1["[51] O = Paid · P = Sent"]
  RA -- "no approval message" --> U2["[57] O = Paid · P = Not Sent"]
  R -- "Payment Check<br/>(only if artwork approved)" --> RP{"[33]"}
  RP -- "outstanding = 0" --> U3["[34] O = Paid"]
  RP -- "outstanding ≠ 0" --> U4["[36] O = Didnt Pay (amount)"]
  T -. "not connected" .-> Q["[14] Iterator → [5] AI call QA → [8] Parse JSON"]
```

## What it checks

For a closed sale on the rep's sales tracker, the scenario checks two systems so the
commission sheet reflects reality:

1. **Close CRM:** the call activity and the lead behind it. The lead's contact name is the
   link to Printavo.
2. **Printavo:** the order for that customer.
   - **Artwork:** has a message with subject "✔️Artwork Approved" been sent? → column P *Artwork Sent*.
   - **Payment:** is `amount_outstanding` 0? → column O *Invoice Paid* (`Paid` or `Didnt Pay (<amount>)`).

## Sheet columns (tab July-Sep)

| Col | Field | Written by |
|---|---|---|
| A | Client / team name (header text is currently a stray sentence) | lookup key |
| B | Team Sport | |
| C | Existing Customer/New Customer | |
| D | Paid Amount | |
| E | percentage | |
| F | commission | |
| G | Paid date | |
| H | Closed Sale | |
| I | Shipped to us | |
| J | Delivered | |
| K | Comment | |
| N | Call Validation | nothing yet (planned: AI call QA) |
| O | Invoice Paid | [51] [57] [34] [36] |
| P | Artwork Sent | [51] [57] |
